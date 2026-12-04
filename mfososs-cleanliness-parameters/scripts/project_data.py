"""Query approved MFOSOSS project data without exposing credentials to the chat."""

import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import secrets
import sys
import tempfile
import time
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import HTTPRedirectHandler, Request, build_opener


ORIGIN = "https://8.141.17.78"
ROOT = "/api/external/v1"


class ApiError(Exception):
    def __init__(self, status, message):
        super().__init__(message)
        self.status = status


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def api(path, token=None, body=None):
    headers = {"Accept": "application/json"}
    data = None
    if token:
        headers["Authorization"] = "Bearer " + token
    if body is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(body).encode()
    request = Request(ORIGIN + ROOT + path, data=data, headers=headers)
    try:
        with build_opener(NoRedirect()).open(request, timeout=45) as response:
            return json.load(response)
    except HTTPError as error:
        try:
            message = json.load(error)["error"]
        except (ValueError, KeyError, TypeError):
            message = "请求未完成"
        raise ApiError(error.code, f"HTTP {error.code} · {message}") from None


@contextmanager
def profile_lock(path):
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    with os.fdopen(os.open(path.with_suffix(".lock"), os.O_CREAT | os.O_RDWR, 0o600), "r+b") as lock:
        if os.name == "nt":
            import msvcrt
            lock.seek(0)
            msvcrt.locking(lock.fileno(), msvcrt.LK_LOCK, 1)
        else:
            import fcntl
            fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
        yield


def save(path, state):
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False, encoding="utf-8") as temp:
        try:
            json.dump(state, temp)
            temp.flush()
            os.fsync(temp.fileno())
            temp.close()
            os.replace(temp.name, path)
        finally:
            if os.path.exists(temp.name):
                os.unlink(temp.name)


def connect(path, state, force):
    pending = state.get("pending")
    if pending:
        try:
            result = api("/token", body={"verifier": pending["verifier"]})
        except ApiError as error:
            if error.status == 410 or (error.status == 409 and pending["until"] <= time.time()):
                pending = None
            elif error.status != 409:
                raise
        else:
            token = result.get("api_key", "")
            if not re.fullmatch(r"mfk_[a-f0-9]{64}", token):
                raise ValueError("服务返回的凭据格式无效")
            save(path, {"api_key": token, "expires_at": result["expires_at"]})
            return token
    if not pending:
        if not force and not state.get("pending") and state.get("api_key"):
            expiry = datetime.fromisoformat(state["expires_at"].replace("Z", "+00:00"))
            if expiry > datetime.now(timezone.utc):
                return state["api_key"]
        pending = {"verifier": secrets.token_hex(32), "until": time.time() + 600}
        save(path, {**state, "pending": pending})
    challenge = hashlib.sha256(pending["verifier"].encode("ascii")).hexdigest()
    url = ORIGIN + "/account.html?section=api-keys&skill_connect=" + challenge
    raise ApiError(409, f"请在账户页核对连接码 {challenge[:8].upper()} 并确认连接，再继续查询。\n{url}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", default="default", help="独立的本地密钥配置名")
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("connect", "forget", "projects"):
        commands.add_parser(name)
    commands.add_parser("skills").add_argument("menu", nargs="?", help="菜单 ID，不填时列出分类")
    query = commands.add_parser("query", help="执行已登记的项目只读查询")
    query.add_argument("project_id")
    query.add_argument("menu")
    query.add_argument("operation")
    query.add_argument("--params", default="{}", help="操作参数 JSON 对象")
    for name in ("vehicles", "cleanliness"):
        commands.add_parser(name).add_argument("project_id")
    args = parser.parse_args(argv)
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,48}", args.profile):
        parser.error("配置名须为 1 至 48 个字母、数字、连字符或下划线")
    path = Path(os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config") / "mfososs-skills" / (args.profile + ".json")
    token = os.environ.get("MFOSOSS_API_KEY")
    if args.command == "forget" or not token:
        with profile_lock(path):
            if args.command == "forget":
                path.unlink(missing_ok=True)
                print("已清除本地配置。")
                return
            state = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
            token = connect(path, state, args.command == "connect")
    if not re.fullmatch(r"mfk_[a-f0-9]{64}", token):
        raise ValueError("API 密钥格式无效")
    if args.command == "connect":
        api("/projects", token)
        print("已连接，可继续查询项目。")
        return
    endpoint = "/skills" if args.command == "skills" else "/projects"
    if args.command in ("vehicles", "cleanliness"):
        if not re.fullmatch(r"[\w-]+", args.project_id, re.ASCII):
            parser.error("请使用 projects 返回的项目 ID")
        endpoint += "/" + quote(args.project_id, safe="") + "/" + args.command
    params = None
    if args.command == "skills" and args.menu:
        if not re.fullmatch(r"[a-z_]+", args.menu):
            parser.error("请使用目录返回的菜单 ID")
        endpoint += "/" + args.menu
    if args.command == "query":
        if not re.fullmatch(r"[A-Za-z0-9_-]{1,128}", args.project_id) or not all(
            re.fullmatch(r"[a-z_]+", part) for part in (args.menu, args.operation)
        ):
            parser.error("请使用目录返回的项目、菜单和操作 ID")
        params = json.loads(args.params)
        if not isinstance(params, dict):
            parser.error("--params 必须为 JSON 对象")
        endpoint = "/projects/" + args.project_id + "/skills/" + args.menu + "/" + args.operation
    print(json.dumps(api(endpoint, token, params), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (ApiError, URLError, OSError, ValueError) as error:
        sys.exit(str(error))

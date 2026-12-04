---
name: mfososs-project-data
description: 在讨论中查询 MFOSOSS 授权项目的车辆运行状态、最新镜场洁净度实测和采集时间，支持逐项目核对或跨项目对比。
---

# MFOSOSS 项目数据

使用本目录的 `scripts/project_data.py`（Python 3.8 或更新版本，标准库）。新讨论先运行 `projects`，以返回的名称和编号确认项目。`skills` 可列出当前密钥能调用的功能、分类和提问示例。按问题选择车辆或洁净度查询，两类都涉及时各查一次。多项目比较逐个查询，保留各自的观测时间。

```sh
python3 scripts/project_data.py projects
python3 scripts/project_data.py skills
python3 scripts/project_data.py vehicles PROJECT_ID
python3 scripts/project_data.py cleanliness PROJECT_ID
```

车辆的 `as_of` 是快照时间，`observed_at` 是车辆最近一次有效定位时间。`moving` 表示在移动，`recent` 表示有近期定位但未发现移动，其他状态保留为待确认。洁净度的 `latest.value_pct` 是采集点实测百分比，报告时注明 `measured_at`、点位和参考口径。返回 `latest: null` 时说明暂无可用实测。两个接口提供各项目的最新数据。

## 首次连接或切换密钥

首次查询时，脚本会输出 MFOSOSS 账户页的连接链接和核对码。把链接和核对码交给用户。用户登录后在「API 密钥」申请项目及功能，获批后选择对应密钥并确认连接。回到讨论后，用同一配置再次运行 `projects`，脚本会直接领取密钥并查询。

同一账户可为不同讨论保存不同密钥，在命令名前加 `--profile meeting` 选择独立配置。用 `connect` 主动连接另一把密钥，用 `forget` 清除该配置的本地凭据。脚本也可读取调用环境已设置的 `MFOSOSS_API_KEY`。遇到 403，检查所选项目和已批功能，需扩权时由用户在账户页提交范围调整。

## HTTP 接口

服务根地址为 `https://8.141.17.78/api/external/v1`。使用 HTTPS，在请求头传 `Authorization: Bearer <API_KEY>`。查询无需网页 Cookie。列表只返回密钥和账户当前共同有权访问的项目。

| 请求 | 所需授权 | 返回内容 |
| --- | --- | --- |
| `GET /projects` | 有效密钥 | `projects`（id、code、name）、`scopes`、`expires_at` |
| `GET /skills` | 有效密钥 | 已批技能及其项目数据分类、说明、提问示例和所需 scope |
| `GET /projects/{id}/vehicles` | `vehicles:read` | 项目、快照时间、登记车辆数和逐车状态 |
| `GET /projects/{id}/cleanliness` | `cleanliness:read` | 项目、查询时间、最近采集日、该日有效样本数和最新实测 |

自建客户端可直接使用账户页领取的密钥。要按上述方式配对，在客户端本地生成 32 个随机字节并编码为 64 个小写十六进制字符作为 verifier。对这个字符串的 ASCII 字节计算 SHA-256，将小写十六进制摘要作为 `skill_connect` 查询参数传给账户页。本人确认后，10 分钟内向 `POST /token` 提交 JSON 对象 `{"verifier":"<verifier>"}`，响应包含 `api_key` 与 `expires_at`。确认前返回 409，已使用或失效的连接返回 410。数据接口返回 401 表示密钥无效或已过期。

## MCP 客户端

在支持 Streamable HTTP 的客户端添加远程服务 `https://8.141.17.78/api/external/v1/mcp`。从账户页领取已获批的 API 密钥，保存到客户端的凭据设置，以 `Authorization: Bearer <API_KEY>` 发送。真实密钥只保存在本机凭据配置中。

用 `tools/list` 发现工具。先调用 `list_projects`（参数为 `{}`），再从 `projects` 中选择项目，用该项目的 `id` 调用已获批的 `vehicles` 或 `cleanliness`（参数为 `{"project_id":"项目 ID"}`）。结果同时提供文本和 `structuredContent`。管理员调整项目或功能范围后，重新列出项目和工具。组织回答时标注项目、观测时间和数据来源，缺少实测时说明缺失情况。

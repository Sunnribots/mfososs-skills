---
name: mfososs-gps-replay
description: 查询 MFOSOSS 已授权项目的「GPS 记录回放」菜单数据。查询选定日的实际车辆轨迹、回放日历、清洗覆盖和沿途实测。
---

# GPS 记录回放

从已加载的这份 SKILL.md 所在目录执行下列命令，或用该目录中的脚本绝对路径。先确认获批项目并取得这个菜单的操作定义。根据问题选择操作，按返回的参数类型提供项目内的编号或日期。

```sh
python3 scripts/project_data.py projects
python3 scripts/project_data.py skills gps_replay
python3 scripts/project_data.py query PROJECT_ID gps_replay OPERATION --params '{}'
```

例如，可以查询“今天有哪些车辆 GPS 轨迹？”。`OPERATION` 取自该菜单的操作目录。例如 query PROJECT_ID gps_replay coverage --params '{"work_date":"2026-12-04"}' 读取北京时间工作日的覆盖。对同一天再查 replay 核对实际定位和时间断点。

首次使用时在脚本返回的账户地址核对连接码，待管理员批准项目后连接。若请求返回 401，更新环境变量中的密钥，或执行脚本的 connect 命令重新配对。已配置 MCP 的客户端先用 `list_projects` 选定项目，用 `describe_menu` 查看 `gps_replay`，再调用 `gps_replay` 工具。凭据由客户端保存。

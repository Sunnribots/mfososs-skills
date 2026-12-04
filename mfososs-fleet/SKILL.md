---
name: mfososs-fleet
description: 查询 MFOSOSS 已授权项目的「清洗车辆」菜单数据。查询车队、定位、车辆档案、配置、照片和运行摘要。
---

# 清洗车辆

从已加载的这份 SKILL.md 所在目录执行下列命令，或用该目录中的脚本绝对路径。先确认获批项目并取得这个菜单的操作定义。根据问题选择操作，按返回的参数类型提供项目内的编号或日期。

```sh
python3 scripts/project_data.py projects
python3 scripts/project_data.py skills fleet
python3 scripts/project_data.py query PROJECT_ID fleet OPERATION --params '{}'
```

例如，可以查询“项目登记了哪些清洗车辆？”。`OPERATION` 取自该菜单的操作目录。依照操作定义提供筛选条件。若返回 next_offset，将它作为下一次的 offset；若返回 next，按该操作定义传入 before 或组合游标。保留项目与原筛选条件。

首次使用时在脚本返回的账户地址核对连接码，待管理员批准项目后连接。若请求返回 401，更新环境变量中的密钥，或执行脚本的 connect 命令重新配对。已配置 MCP 的客户端先用 `list_projects` 选定项目，用 `describe_menu` 查看 `fleet`，再调用 `fleet` 工具。凭据由客户端保存。

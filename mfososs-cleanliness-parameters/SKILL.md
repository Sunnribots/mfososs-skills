---
name: mfososs-cleanliness-parameters
description: 查询 MFOSOSS 已授权项目的「洁净度参数」菜单数据。查询洁净度月历、按日实测、采样明细、参考方式、历史趋势与抽检参数。
---

# 洁净度参数

从已加载的这份 SKILL.md 所在目录执行下列命令，或用该目录中的脚本绝对路径。先确认获批项目并取得这个菜单的操作定义。根据问题选择操作，按返回的参数类型提供项目内的编号或日期。

```sh
python3 scripts/project_data.py projects
python3 scripts/project_data.py skills cleanliness_parameters
python3 scripts/project_data.py query PROJECT_ID cleanliness_parameters OPERATION --params '{}'
```

例如，可以查询“这个项目用什么洁净度参考口径？”。`OPERATION` 取自该菜单的操作目录。依照操作定义提供筛选条件。若返回 next_offset，将它作为下一次的 offset；若返回 next，按该操作定义传入 before 或组合游标。保留项目与原筛选条件。

首次使用时在脚本返回的账户地址核对连接码，待管理员批准项目后连接。若请求返回 401，更新环境变量中的密钥，或执行脚本的 connect 命令重新配对。已配置 MCP 的客户端先用 `list_projects` 选定项目，用 `describe_menu` 查看 `cleanliness_parameters`，再调用 `cleanliness_parameters` 工具。凭据由客户端保存。

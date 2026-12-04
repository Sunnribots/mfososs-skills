---
name: mfososs-simulation
description: 查询 MFOSOSS 已授权项目的「体系建模与推演」菜单数据。查找独立推演站的想定、配置版本和运行结果，读取历史推演档案或对比运行。
---

# 体系建模与推演

从已加载的这份 SKILL.md 所在目录执行下列命令，或用该目录中的脚本绝对路径。先确认获批项目并取得这个菜单的操作定义。根据问题选择操作，按返回的参数类型提供项目内的编号或日期。

```sh
python3 scripts/project_data.py projects
python3 scripts/project_data.py skills simulation
python3 scripts/project_data.py query PROJECT_ID simulation OPERATION --params '{}'
```

例如，可以查询“当前项目保存了哪些仿真方案？”。`OPERATION` 取自该菜单的操作目录。用 report_runs 按完工时间查最近一次已完成运行，保留 scenario_id 和 id。把 id 作为 run_id 交给 run_record 查看冻结配置，再调用 run，明确使用 first_pass 或 horizon。多个项目各查一次，记录各自的想定、运行编号、配置版本与时间。

首次使用时在脚本返回的账户地址核对连接码，待管理员批准项目后连接。若请求返回 401，更新环境变量中的密钥，或执行脚本的 connect 命令重新配对。已配置 MCP 的客户端先用 `list_projects` 选定项目，用 `describe_menu` 查看 `simulation`，再调用 `simulation` 工具。凭据由客户端保存。

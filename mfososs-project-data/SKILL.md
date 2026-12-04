---
name: mfososs-project-data
description: 在讨论中按获批项目查询 MFOSOSS 工作台的数据。用于跨菜单问题，或需要选择镜场、车辆、GPS、推演、运营等不同来源时。
---

# MFOSOSS 项目数据

从已加载的这份 SKILL.md 所在目录执行示例，或用其中脚本的绝对路径。先确认本次讨论可访问的项目，再按工作台菜单发现操作。所有查询使用当前获批项目的只读权限。

```sh
python3 scripts/project_data.py projects
python3 scripts/project_data.py skills
python3 scripts/project_data.py skills simulation
python3 scripts/project_data.py query PROJECT_ID simulation scenarios --params '{"search":"夜班"}'
```

`skills MENU` 返回操作 ID、参数类型和必填项。按菜单与操作选择日期和编号，每步核对返回的项目 ID。

- 对比两个项目最近完成的推演时，对每个项目调用 `simulation report_runs`，按返回顺序取最近完工的条目，保留 `scenario_id` 和运行的 `id`。将后者作为 `run_id`，调用 `run_record` 读取冻结配置，再用同一 `basis` 调用 `run`。首扫用 `first_pass`，排期末用 `horizon`。项目内两次已完成运行可直接调用 `comparison` 或 `project_report`。按方案名称提问时用 `scenarios` 搜索，同名时用编号和课题确认。
- 查两项目同日现场覆盖时，分别用 `gps_replay coverage --params '{"work_date":"2026-12-04"}'`，替换为指定北京时间日期。用同日的 `replay` 核对定位和轨迹断点，保留实际观测与推演数值各自的来源。
- 查某个体系版本时，先读 `project_bom list`，用 BOM 的名称、代码和类型定位。将该行的 `id` 作为 `versions` 的 `bom_id`，将所选版本行的 `id` 作为 `export` 的 `version_id`，引用版本序号及状态。
- 有 `next_offset` 时传入下一页的 `offset`。运行报告目录若返回 `next`，传入 `before`。保留原项目和筛选条件。如果操作定义没有分页参数，直接使用返回内容。

首次连接时脚本给出账户页地址。在客户端打开该地址核对连接码，管理员批准项目后确认连接，再重试原命令。也可使用环境变量 `MFOSOSS_API_KEY`。返回 401 时，更新或清除已失效的环境变量，或用脚本的 connect 命令重新配对。密钥只保存在使用者环境，勿贴入对话或源文件。

MCP 客户端可连接 `https://8.141.17.78/api/external/v1/mcp` 并配置 Bearer 凭据。使用 `list_projects` 获取项目，`describe_menu` 获取操作定义，接着调用同名菜单工具，传入 `project_id`、`operation` 和 `params`。少数账户级功能只返回本人在所选项目的身份。

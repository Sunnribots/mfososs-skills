# MFOSOSS 工作台 Skills

用本人密钥查询管理员已批准的项目。一个项目授权覆盖该项目全部菜单数据。运营指标来自工作台计算，仿真指标来自所选择的想定与运行记录。

跨菜单讨论安装 `mfososs-project-data`，只需要一个菜单也可直接安装下表中的 Skill。

```sh
npx skills add Sunnribots/mfososs-skills --skill mfososs-project-data
npx skills add Sunnribots/mfososs-skills --skill mfososs-simulation
```

[下载跨菜单 Skill](https://8.141.17.78/skills/mfososs-project-data.zip) · [下载全部菜单 Skills](https://8.141.17.78/skills/mfososs-menu-skills.zip) · [申请项目授权](https://8.141.17.78/account.html?section=api-keys)

手工安装时，将 ZIP 内所需的 Skill 目录解压到客户端的 skills 目录。每个已安装目录中应同时包含 `SKILL.md` 和 `scripts/project_data.py`。

| 工作台菜单 | 安装名称 | 只读操作数 |
| --- | --- | ---: |
| 全部项目 | `mfososs-projects` | 2 |
| 项目地图 | `mfososs-project-map` | 7 |
| 镜场与镜面 | `mfososs-mirror-fields` | 5 |
| 清洗车辆 | `mfososs-fleet` | 5 |
| 项目资料 | `mfososs-project-profile` | 5 |
| 项目组成 | `mfososs-project-bom` | 9 |
| 边侧设备 | `mfososs-edge-devices` | 6 |
| 洁净度参数 | `mfososs-cleanliness-parameters` | 12 |
| GPS 记录回放 | `mfososs-gps-replay` | 5 |
| 体系建模与推演 | `mfososs-simulation` | 23 |
| 运营与任务 | `mfososs-operations` | 17 |
| 抽检与项目人员 | `mfososs-inspections` | 3 |
| 现场任务下发 | `mfososs-onsite-tasks` | 5 |
| 账户设置 | `mfososs-account` | 1 |
| 角色与权限 | `mfososs-roles` | 2 |
| 现场日记 | `mfososs-field-diary` | 4 |
| 扫码绑定 | `mfososs-bindings` | 1 |
| 注册 GPS 信标器 | `mfososs-beacons` | 2 |
| 组成项库 | `mfososs-shared-components` | 2 |

远程 MCP 地址为 `https://8.141.17.78/api/external/v1/mcp`。使用 Bearer 凭据。通过 `list_projects` 列出获批项目，`describe_menu` 查看参数定义，再调用菜单同名工具。项目、角色和密钥撤销在每次请求时重新校验。

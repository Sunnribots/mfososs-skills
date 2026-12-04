---
name: mfososs-project-bom
description: 查询 MFOSOSS 已授权项目的「项目组成」菜单数据。查询 EBOM、MBOM、BBOM、SBOM、版本差异、实体参数和组成项用途。
---

# 项目组成

从已加载的这份 SKILL.md 所在目录执行下列命令，或用该目录中的脚本绝对路径。先确认获批项目并取得这个菜单的操作定义。根据问题选择操作，按返回的参数类型提供项目内的编号或日期。

```sh
python3 scripts/project_data.py projects
python3 scripts/project_data.py skills project_bom
python3 scripts/project_data.py query PROJECT_ID project_bom OPERATION --params '{}'
```

例如，可以查询“项目有哪些 BOM 版本？”。`OPERATION` 取自该菜单的操作目录。先用 list 按名称、类型和代码选组成。将行的 id 作为 versions 的 bom_id，再用选中版本行的 id 作为 export 的 version_id。保留 BOM 代码、seq、state 和 revision。

首次使用时在脚本返回的账户地址核对连接码，待管理员批准项目后连接。若请求返回 401，更新环境变量中的密钥，或执行脚本的 connect 命令重新配对。已配置 MCP 的客户端先用 `list_projects` 选定项目，用 `describe_menu` 查看 `project_bom`，再调用 `project_bom` 工具。凭据由客户端保存。

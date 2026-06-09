# Codex Workflow Skills

面向 Codex / AI 编程重度用户的一组高质量工作流 skills，重点解决四类问题：把想法变成可执行规格、提升代码执行质量、把项目包装成开源仓库、评估和改进自定义 skill。

[English README](README.md)

## 这个项目解决什么问题

很多 AI 编程失败不是因为模型不会写代码，而是因为工作流太松散：

- 需求没有规格，直接进入实现。
- Codex 改了文件，但没有可靠验证。
- 本地原型能跑，却不像一个可以公开发布的 GitHub 项目。
- 自定义 skill 看起来有用，但触发描述、资源组织和验证路径不稳定。

这个仓库把这些高频问题沉淀成可复用 Codex skills，并配套验证脚本、forward-test fixtures、示例输出、plugin manifest 和发布检查。

## 包含的 Skills

| Skill | 适用场景 | 示例调用 |
| --- | --- | --- |
| `idea-to-spec` | 把模糊想法变成可实现规格、验收标准和 Codex 任务拆解。 | `Use $idea-to-spec to turn this app idea into a buildable spec.` |
| `execution-quality` | 让 Codex 在改代码时先检查仓库、保护用户改动、运行验证，并给出证据。 | `Use $execution-quality to finish this bug fix and prove it works.` |
| `oss-project-packager` | 把本地原型或工具包装成适合 GitHub 发布的开源项目。 | `Use $oss-project-packager to make this repo ready for open source.` |
| `skill-forge-evaluator` | 评审 Codex skill 的触发质量、工作流、资源组织和 forward-test 设计。 | `Use $skill-forge-evaluator to review this skill before release.` |

## 应该用哪个 Skill

| 你的情况 | 推荐 |
| --- | --- |
| 有想法，但还没有清晰规格。 | `idea-to-spec` |
| 正在让 Codex 改代码，担心它半途而废或没验证。 | `execution-quality` |
| 想把项目发布到 GitHub。 | `oss-project-packager` |
| 正在创建、评审或发布 Codex skill。 | `skill-forge-evaluator` |

## 本地安装

预览将安装哪些 skills：

```bash
python scripts/install_local.py --dry-run
```

安装到用户级 skills 目录：

```bash
python scripts/install_local.py
```

默认目标目录：

```text
$HOME/.agents/skills
```

已有同名 skill 时默认跳过，避免覆盖你的本地修改。若要用当前仓库版本覆盖已安装副本：

```bash
python scripts/install_local.py --force
```

常用管理命令：

```bash
python scripts/install_local.py --list
python scripts/install_local.py --backup
python scripts/install_local.py --restore <backup-path>
python scripts/install_local.py --uninstall
python scripts/install_local.py --uninstall --force
```

如果 Codex 没有识别新安装或更新的 skill，重启 Codex。

## 验证

运行单元测试：

```bash
python -m unittest tests.test_skill_scripts
```

验证 skill 结构和资源链接：

```bash
python scripts/validate_all.py
```

检查 forward-test fixtures：

```bash
python scripts/run_forward_tests.py
```

检查发布准备状态：

```bash
python scripts/check_release_ready.py
```

打包 Codex plugin：

```bash
python scripts/package_plugin.py
```

## 示例输出

- [idea-to-spec 示例规格](examples/idea-to-spec/sample-output.md)
- [execution-quality 最终回复示例](examples/execution-quality/final-response.md)
- [oss-project-packager 审计输出](examples/oss-project-packager/audit-output.json)
- [skill-forge-evaluator 评审输出](examples/skill-forge-evaluator/review-output.md)

## Plugin 和 Registry

仓库包含 [.codex-plugin/plugin.json](.codex-plugin/plugin.json)，可以作为 Codex plugin 进行分发。

[registry.json](registry.json) 提供机器可读的 skill 清单，包括：

- skill 名称
- 简介
- 触发示例
- 脚本入口
- 验证命令

## 质量保障

- CI 在 Ubuntu、Windows、macOS 上运行测试和验证。
- Dependabot 跟踪 GitHub Actions 依赖更新。
- OpenSSF Scorecard 每周运行并上传 SARIF。
- `scripts/check_release_ready.py` 检查核心文件、示例、forward tests、plugin metadata 和发布文档。
- `scripts/package_plugin.py` 生成 plugin zip 和 SHA256 校验文件。

## 推送到 GitHub

如果你已经创建了 GitHub 仓库：

```bash
git remote add origin https://github.com/<owner>/<repo>.git
git push -u origin main
```

推送后，把英文 README 里的 `OWNER/REPO` badge 占位符替换成真实仓库路径。

## License

MIT. See [LICENSE](LICENSE).

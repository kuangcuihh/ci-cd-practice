# ci-cd-practice

一个用于学习 CI/CD 的最小 Python 项目：**文件夹体检报告**。

## 本地运行

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt

# 跑测试
pytest

# 跑代码检查
ruff check .

# 运行脚本
python -m app.folder_report .
```

## 第 1 周学习任务

| 天 | 任务 | 验收 |
| --- | --- | --- |
| Day 1 | 本地跑通 `pytest` 和 `ruff check .`，读懂 `tests/test_folder_report.py` | 全部通过，知道每个测试在测什么 |
| Day 2 | 注册/登录 GitHub，新建空仓库 `ci-cd-practice`（不要勾选 README） | 仓库创建成功 |
| Day 3 | 本地 `git init`、提交、关联远程并 push 到 `main` | GitHub 上能看到代码 |
| Day 4 | 打开仓库 **Actions** 标签页，观察 `CI` 流水线自动运行 | 看到绿色 ✓ |
| Day 5 | 阅读 `.github/workflows/ci.yml`，逐行说出每一步在做什么 | 能口述 5 个 step 的作用 |
| Day 6 | **破坏实验**：改坏 `human_size` 的返回值，push 后观察 CI 变红，再修复 | 经历一次红 → 绿 |
| Day 7 | 新建分支 → 改代码 → 开 PR，观察 PR 上的 CI 检查 | PR 上出现检查项 |

## 第 1 周必须理解的 5 个词

- **CI（持续集成）**：每次提交都自动跑检查 + 测试，尽早发现问题。
- **Workflow**：一个自动化流程，对应一个 YAML 文件。
- **Trigger（触发器）**：`on:` 决定什么时候跑（push / pull_request / 手动）。
- **Job / Step**：Job 是一组在同一个运行环境里的步骤；Step 是具体命令或 Action。
- **Runner**：执行流水线的机器，`ubuntu-latest` 就是 GitHub 提供的 Linux 虚拟机。

## 下一步（第 2 周预告）

- 依赖缓存（`cache: pip`）
- 多版本矩阵（3.9 / 3.10 / 3.11 / 3.12）
- 覆盖率报告
- `pre-commit` 本地钩子
- 分支保护规则

# pygame-dodge-game（第 6 周实验版）

本项目已按课程实验要求整理，支持在 PyCharm 中进行 AI 辅助开发、测试与 Git 提交。

## 老师要求对照

1. 已使用 Git 管理项目（包含 `.git`）。
2. 项目可直接关联 gitee 远程仓库。
3. 可在 PyCharm 打开并运行（入口文件：`main.py`）。
4. 提供 AI 提示词目录：`prompt/skill.md`。
5. 提供基础自动化测试：`tests/test_score_store.py`。
6. 可完成本地提交并 push 回 gitee。

## 项目结构

```text
pygame-dodge-game/
├─ .agents/
│  └─ skills/
│     └─ fastapi-crud/
│        ├─ SKILL.md
│        └─ example.py
├─ prompt/
│  └─ skill.md
├─ tests/
│  └─ test_score_store.py
├─ game.py
├─ main.py
├─ score_store.py
├─ settings.py
└─ requirement.txt
```

## 运行方式

```bash
pip install -r requirement.txt
python main.py
```

## 测试方式（敏捷迭代）

```bash
python -m unittest tests/test_score_store.py
```

## gitee 提交示例

```bash
git add .
git commit -m "feat: align project with week6 lab requirements"
git push origin master
```

# Zhisuda · 职速达 — `zhisuda-showcase`

An AI-assisted job-search desktop workbench uniting resume editing, section-level suggestion review, job tracking, and mock-interview practice.

面向求职者的 AI 求职辅助工作台，将简历编辑、逐段建议对照、岗位管理与模拟面试练习整合在清晰的工作流中。

> **Public Links / 公开入口（已核验可达）**
> - **Official Website / 官网首页**：[https://zhisuda.zhijingplatform.top/](https://zhisuda.zhijingplatform.top/)
> - **Public Changelog / 更新日志**：[https://zhisuda.zhijingplatform.top/changelog/](https://zhisuda.zhijingplatform.top/changelog/)
> - **Historical Reference / 早期外部公开版本**：[`zsrd-xto/zhisuda-desktop`](https://github.com/zsrd-xto/zhisuda-desktop)（早期外部公开版本，仅作历史参考，**本仓不复制其代码**）

---

## Showcase Highlights · 项目要点

- **Resume Workbench / 简历工作台**：Edit structured resume sections, generate section-level suggestions against a target job description, inspect side-by-side changes, and adopt only after explicit confirmation.
- **Explicit Save & Version Integrity / 显式保存与版本边界**：Separate dirty, saving, saved, and failed states so unconfirmed changes are never mistaken for persisted drafts; stale AI proposals never silently overwrite newer edits.
- **Mock Interview Practice / 模拟面试**：Practice structured questions and follow-ups grounded in user-provided drafts; designed strictly as preparation assistance rather than hiring guarantees.

---

## Standalone Fictional Demo · 独立虚构示例与测试

To illustrate one core safety invariant without publishing private source code, this repository ships a **brand-new, standalone, 100% fictional Python example** (`stale_suggestion_demo.py`) and zero-dependency standard-library unit tests (`test_stale_suggestion_demo.py`).

为在不公开生产源码的前提下展示核心防覆盖逻辑，本仓新增了**完全独立、全虚构**的 Python 标准库示例与单元测试：

1. Proposals bind to both `base_revision` and every target section's `original_text`.
2. Any edit before adoption rejects the entire batch atomically (`stale_revision` / `original_text_changed`), preserving newer user text.
3. Undo restores pre-adoption text only while `revision` and adopted texts remain unchanged; any subsequent manual edit invalidates undo (`undo_invalidated_by_edit`).

### Run & Verify · 运行与验证

Requires Python 3.10+ (standard library only).

```sh
python stale_suggestion_demo.py
python -m unittest -v test_stale_suggestion_demo.py
```

---

## Public Scope · 公开范围说明

- 本仓为项目展示仓库，**不提供**生产源码、历史私有提交、真实求职数据、密钥配置或安装包。
- This showcase repository contains documentation and a standalone fictional demo only — no production source code, user data, credentials, or installers are included.

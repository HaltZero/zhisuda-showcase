# Zhisuda · 职速达

Zhisuda helps university students tailor a résumé to a job description and practice interviews. The résumé editor and mock interviews are available on the web and on Windows.

[Website](https://zhisuda.zhijingplatform.top/) · [Web workspace](https://zhisuda.zhijingplatform.top/app/) · [Release notes](https://zhisuda.zhijingplatform.top/changelog/) · [Earlier public version](https://github.com/zsrd-xto/zhisuda-desktop)

职速达面向大学生求职。网页版和 Windows 客户端都支持导入、编辑和预览简历。选定目标岗位后，可以逐段对照原文和 AI 建议，自行决定采纳哪些修改。模拟面试会根据回答继续追问，结束后可以回顾作答表现。

## Job search skills

**[Try three résumé edits](https://zhisuda-skills.prettylace32.chatgpt.site/?lang=en&from=github)** · **[用中文试三道题](https://zhisuda-skills.prettylace32.chatgpt.site/?lang=zh&from=github)** · No signup or upload.

Suppose your project log says *“I checked 120 test records for missing IDs.”* Would you put *“Fixed 120 errors”* on your résumé? The log only counts rows checked. Before claiming a fix, look for the error count and a test showing what changed.

| What you want to do | Standalone skill on SkillHQ | Price |
| --- | --- | --- |
| Compare a résumé with a job ad and accept individual edits with supporting evidence | [Resume Fit & Review](https://skillhq.dev/skills/haltzero/zhisuda-resume-fit-review) | €5 |
| Compare postings you supply and flag unclear pay or location requirements | [Job Finder](https://skillhq.dev/skills/haltzero/zhisuda-job-finder) | €5 |
| Practise one question at a time and review quotes from your answers | [Interview Coach](https://skillhq.dev/skills/haltzero/zhisuda-interview-coach) | €5 |
| Sort due dates and carry your updated application list into the next session | [Application Tracker](https://skillhq.dev/skills/haltzero/zhisuda-application-tracker) | Free |

[Follow one fictional QA internship through all four skills](examples/qa-internship.md) · [中文速览](examples/qa-internship.md#中文速览)

Use the skills in a compatible agent such as Claude Code. Each €5 skill is a one-time purchase. Agent usage costs are separate. [Application Tracker is also free on Agensi](https://www.agensi.io/skills/zhisuda-application-tracker-for-follow-ups).

按需选择简历审阅、岗位对比、模拟面试或免费的投递跟进工具。建议先用脱敏材料练习。四款 Skill 独立于网页版和 Windows 客户端，不会自动投递。

## Résumé review and interview practice

- **Edit and preview.** Import a résumé, revise individual sections, and preview the document. On Windows, the editor shows unsaved changes, saves in progress, and whether a save succeeded.
- **Review suggestions.** Compare the draft with AI suggestions based on the target job description. Review the wording side by side and choose which changes to accept, one section at a time.
- **Practice and review.** Answer mock interview questions, respond to follow-ups, and review the session afterward.

## Application tracking on Windows

The Windows client (version 0.1.9) also supports job filters, saved positions, and an application board. Students can shortlist openings and track each application as it moves through the hiring process.

## Technical example

<details>
<summary>Revision checks for résumé suggestions and undo</summary>

The [Python example](stale_suggestion_demo.py) runs offline with a fictional résumé and fixed suggestions. It contains no applicant data or private application code.

[Applying a suggestion](stale_suggestion_demo.py#L102-L134) checks the draft’s `base_revision` and every target section’s `original_text` before changing any section.

- A manual edit advances the draft from revision 0 to 1. The old batch fails with `stale_revision` even if the edit was in another section.
- A mismatch in the original text rejects the entire batch with `original_text_changed`, even when the revision matches.
- A fresh batch advances the draft to revision 2 and records the previous and adopted text.

[Undo](stale_suggestion_demo.py#L137-L149) restores the previous text only while the revision and adopted passages still match. Another edit advances the draft to revision 3 and blocks undo with `undo_invalidated_by_edit`. A change to the adopted text with the same revision returns `adopted_text_changed`.

The [unit tests](test_stale_suggestion_demo.py) cover adoption, rejection, successful undo, and both undo checks. The example and tests use the Python 3.10+ standard library.

```sh
python stale_suggestion_demo.py
python -m unittest -v test_stale_suggestion_demo.py
```

</details>

## Contact · 合作联系

For Zhisuda product inquiries and collaboration: [jason.haozhe.yuan@gmail.com](mailto:jason.haozhe.yuan@gmail.com).

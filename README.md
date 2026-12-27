# Zhisuda · 职速达

Zhisuda helps university students tailor a résumé to a job description and practice interviews. The résumé editor and mock interviews are available on the web and on Windows.

[Website](https://zhisuda.zhijingplatform.top/) · [Web workspace](https://zhisuda.zhijingplatform.top/app/) · [Release notes](https://zhisuda.zhijingplatform.top/changelog/) · [Earlier public version](https://github.com/zsrd-xto/zhisuda-desktop)

职速达面向大学生求职。网页版和 Windows 客户端都支持导入、编辑和预览简历。选定目标岗位后，可以逐段对照原文和 AI 建议，自行决定采纳哪些修改。模拟面试会根据回答继续追问，结束后可以回顾作答表现。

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

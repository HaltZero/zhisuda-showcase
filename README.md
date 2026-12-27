# Zhisuda · 职速达

You correct a date on your résumé. A few seconds later, an AI rewrite arrives with the old date. Should you still be able to apply it with one click?

I want the correction to survive that click. In [Zhisuda](https://zhisuda.zhijingplatform.top/), you see your draft and the suggested wording side by side. The suggestions take the target job description into account, and you decide what to accept, section by section.

The desktop app shows when you have unsaved changes, when a save is in progress, and whether it succeeded. You can also track jobs and practice answering mock interview questions and follow-ups based on your draft.

职速达里，我最在意的是改稿的先后顺序。对照建议时，你可能顺手改了简历里的一个日期。旧建议不该把日期改回去，点撤销时也得保住你后来写的内容。

[Release notes](https://zhisuda.zhijingplatform.top/changelog/) · [Earlier public version in zsrd-xto/zhisuda-desktop](https://github.com/zsrd-xto/zhisuda-desktop)

## What happens between review and acceptance

I used a fictional résumé in a [standalone Python example](stale_suggestion_demo.py). The first suggestion rewrites a paragraph about a campus reading group. While it’s pending, the writer edits that paragraph by hand. The draft moves from revision 0 to 1.

Each batch records the draft’s `base_revision` and the `original_text` of every section it would change. [The apply function](stale_suggestion_demo.py#L102-L134) checks both before writing anything.

- The first suggestion fails with `stale_revision`. Editing a different section would also change the draft’s revision and block the batch.
- If the revision matches but a target section’s text differs, the check returns `original_text_changed`. Every section keeps its current text.
- A fresh suggestion passes both checks. Applying it moves the draft to revision 2 and records the text before and after the change.

## When undo would erase a later edit

[Undo](stale_suggestion_demo.py#L137-L149) can restore the previous wording while the revision and all adopted passages still match the saved record. In the example, the writer makes another edit at revision 3. Undo then returns `undo_invalidated_by_edit` and leaves that edit in place. If the revision matches but the wording has changed, the check returns `adopted_text_changed`.

The [tests](test_stale_suggestion_demo.py) cover a successful undo and both failure cases. The example uses fixed suggestions and runs offline with the Python 3.10+ standard library.

```sh
python stale_suggestion_demo.py
python -m unittest -v test_stale_suggestion_demo.py
```

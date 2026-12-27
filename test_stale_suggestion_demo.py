"""Standard-library unit tests for stale_suggestion_demo."""

import unittest

from stale_suggestion_demo import (
    AdoptionReceipt,
    SuggestionBatch,
    SuggestionItem,
    apply_suggestions,
    create_fictional_draft,
    edit_section,
    propose_suggestions,
    undo_adoption,
)


class StaleSuggestionDemoTest(unittest.TestCase):
    def test_clean_batch_adoption_updates_only_targets_and_advances_revision(self) -> None:
        draft = create_fictional_draft()
        original_project = draft.sections["project"]
        batch = propose_suggestions(
            draft,
            {"summary": "Coordinated campus reading-group schedules and archived attendance logs."},
        )

        result = apply_suggestions(draft, batch)
        self.assertTrue(result.ok)
        self.assertEqual(result.reason, "applied")
        self.assertIsNotNone(result.receipt)
        self.assertEqual(result.draft.revision, 1)
        self.assertEqual(
            result.draft.sections["summary"],
            "Coordinated campus reading-group schedules and archived attendance logs.",
        )
        self.assertEqual(result.draft.sections["project"], original_project)

    def test_editing_target_section_invalidates_stale_suggestion(self) -> None:
        draft = create_fictional_draft()
        batch = propose_suggestions(
            draft,
            {"summary": "AI rewrite proposal."},
        )
        newer_text = "User wrote a newer summary before clicking adopt."
        edited = edit_section(draft, "summary", newer_text)

        result = apply_suggestions(edited, batch)
        self.assertFalse(result.ok)
        self.assertEqual(result.reason, "stale_revision")
        self.assertEqual(result.draft.sections["summary"], newer_text)
        self.assertEqual(result.draft.revision, edited.revision)

    def test_editing_another_section_rejects_entire_batch_atomically(self) -> None:
        draft = create_fictional_draft()
        original_summary = draft.sections["summary"]
        batch = propose_suggestions(
            draft,
            {
                "summary": "Proposed summary rewrite.",
                "project": "Proposed project rewrite.",
            },
        )
        edited = edit_section(draft, "project", "Newer manual project description.")

        result = apply_suggestions(edited, batch)
        self.assertFalse(result.ok)
        self.assertEqual(result.reason, "stale_revision")
        self.assertEqual(result.draft.sections["summary"], original_summary)
        self.assertEqual(result.draft.sections["project"], "Newer manual project description.")

    def test_matching_revision_with_changed_original_text_is_rejected(self) -> None:
        draft = create_fictional_draft()
        forged_batch = SuggestionBatch(
            base_revision=draft.revision,
            items=(
                SuggestionItem(
                    section_id="summary",
                    original_text="Different baseline text.",
                    proposed_text="Should never overwrite.",
                ),
            ),
        )

        result = apply_suggestions(draft, forged_batch)
        self.assertFalse(result.ok)
        self.assertEqual(result.reason, "original_text_changed")
        self.assertEqual(result.draft.sections["summary"], draft.sections["summary"])

    def test_valid_undo_restores_exact_pre_adoption_text(self) -> None:
        draft = create_fictional_draft()
        original_summary = draft.sections["summary"]
        batch = propose_suggestions(draft, {"summary": "Revised fictional summary."})
        applied = apply_suggestions(draft, batch)
        self.assertTrue(applied.ok)
        self.assertIsNotNone(applied.receipt)

        undone = undo_adoption(applied.draft, applied.receipt)  # type: ignore[arg-type]
        self.assertTrue(undone.ok)
        self.assertEqual(undone.reason, "undone")
        self.assertEqual(undone.draft.sections["summary"], original_summary)
        self.assertEqual(undone.draft.revision, 2)

    def test_post_adoption_manual_edit_invalidates_undo(self) -> None:
        draft = create_fictional_draft()
        batch = propose_suggestions(draft, {"summary": "Revised fictional summary."})
        applied = apply_suggestions(draft, batch)
        self.assertTrue(applied.ok)
        self.assertIsNotNone(applied.receipt)

        later_text = "Subsequent manual edit after adoption."
        edited = edit_section(applied.draft, "summary", later_text)
        undone = undo_adoption(edited, applied.receipt)  # type: ignore[arg-type]
        self.assertFalse(undone.ok)
        self.assertEqual(undone.reason, "undo_invalidated_by_edit")
        self.assertEqual(undone.draft.sections["summary"], later_text)

    def test_undo_detects_mismatched_adopted_text_even_if_revision_matches(self) -> None:
        draft = create_fictional_draft()
        forged_receipt = AdoptionReceipt(
            applied_revision=draft.revision,
            previous_texts=(("summary", "Old text."),),
            adopted_texts=(("summary", "Expected adopted text."),),
        )
        result = undo_adoption(draft, forged_receipt)
        self.assertFalse(result.ok)
        self.assertEqual(result.reason, "adopted_text_changed")

    def test_invalid_proposals_fail_cleanly(self) -> None:
        draft = create_fictional_draft()
        with self.assertRaises(ValueError):
            propose_suggestions(draft, {})
        with self.assertRaises(KeyError):
            propose_suggestions(draft, {"nonexistent": "Text."})
        with self.assertRaises(ValueError):
            propose_suggestions(draft, {"summary": "   "})
        with self.assertRaises(ValueError):
            propose_suggestions(draft, {"summary": draft.sections["summary"]})


if __name__ == "__main__":
    unittest.main()

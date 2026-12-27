"""Standalone fictional demo of stale resume-suggestion invalidation.

Uses Python standard library only. Contains no production source code,
no real job-seeker data, and no external API calls.
"""

from dataclasses import dataclass
from typing import Mapping


@dataclass(frozen=True)
class ResumeDraft:
    """Immutable snapshot of a fictional resume draft."""

    sections: dict[str, str]
    revision: int = 0


@dataclass(frozen=True)
class SuggestionItem:
    """Single-section rewrite proposal bound to the exact text it was generated from."""

    section_id: str
    original_text: str
    proposed_text: str


@dataclass(frozen=True)
class SuggestionBatch:
    """Atomic proposal batch pinned to a base draft revision."""

    base_revision: int
    items: tuple[SuggestionItem, ...]


@dataclass(frozen=True)
class AdoptionReceipt:
    """Receipt required to safely undo a previously adopted suggestion batch."""

    applied_revision: int
    previous_texts: tuple[tuple[str, str], ...]
    adopted_texts: tuple[tuple[str, str], ...]


@dataclass(frozen=True)
class TransitionResult:
    """Outcome of an apply or undo attempt."""

    ok: bool
    draft: ResumeDraft
    reason: str
    receipt: AdoptionReceipt | None = None


def create_fictional_draft() -> ResumeDraft:
    """Create a synthetic draft with zero personal information."""
    return ResumeDraft(
        sections={
            "summary": "Organized campus reading-group schedules and kept attendance notes.",
            "project": "Built a course-note search page for fictional study materials.",
        },
        revision=0,
    )


def edit_section(draft: ResumeDraft, section_id: str, new_text: str) -> ResumeDraft:
    """Apply a user edit and advance the draft revision."""
    if section_id not in draft.sections:
        raise KeyError(f"Unknown section: {section_id}")
    if not isinstance(new_text, str):
        raise ValueError("Section text must be a string.")
    updated = dict(draft.sections)
    updated[section_id] = new_text
    return ResumeDraft(sections=updated, revision=draft.revision + 1)


def propose_suggestions(
    draft: ResumeDraft, proposals: Mapping[str, str]
) -> SuggestionBatch:
    """Capture a proposal batch bound to the draft's current revision and originals."""
    if not proposals:
        raise ValueError("Proposals cannot be empty.")
    items: list[SuggestionItem] = []
    for section_id, proposed_text in proposals.items():
        if section_id not in draft.sections:
            raise KeyError(f"Unknown section: {section_id}")
        if not isinstance(proposed_text, str) or not proposed_text.strip():
            raise ValueError(f"Proposed text for '{section_id}' must be non-empty.")
        original_text = draft.sections[section_id]
        if proposed_text == original_text:
            raise ValueError(f"Proposed text for '{section_id}' matches original text.")
        items.append(
            SuggestionItem(
                section_id=section_id,
                original_text=original_text,
                proposed_text=proposed_text,
            )
        )
    return SuggestionBatch(base_revision=draft.revision, items=tuple(items))


def apply_suggestions(draft: ResumeDraft, batch: SuggestionBatch) -> TransitionResult:
    """Adopt a batch atomically only if revision and every original section still match."""
    if not batch.items:
        return TransitionResult(ok=False, draft=draft, reason="empty_batch")
    seen_sections = {item.section_id for item in batch.items}
    if len(seen_sections) != len(batch.items):
        return TransitionResult(ok=False, draft=draft, reason="duplicate_section")
    if draft.revision != batch.base_revision:
        return TransitionResult(ok=False, draft=draft, reason="stale_revision")
    for item in batch.items:
        if item.section_id not in draft.sections:
            return TransitionResult(ok=False, draft=draft, reason="missing_section")
        if draft.sections[item.section_id] != item.original_text:
            return TransitionResult(ok=False, draft=draft, reason="original_text_changed")
        if not item.proposed_text.strip() or item.proposed_text == item.original_text:
            return TransitionResult(ok=False, draft=draft, reason="invalid_proposal")

    updated = dict(draft.sections)
    previous_texts: list[tuple[str, str]] = []
    adopted_texts: list[tuple[str, str]] = []
    for item in batch.items:
        previous_texts.append((item.section_id, item.original_text))
        adopted_texts.append((item.section_id, item.proposed_text))
        updated[item.section_id] = item.proposed_text

    next_revision = draft.revision + 1
    next_draft = ResumeDraft(sections=updated, revision=next_revision)
    receipt = AdoptionReceipt(
        applied_revision=next_revision,
        previous_texts=tuple(previous_texts),
        adopted_texts=tuple(adopted_texts),
    )
    return TransitionResult(ok=True, draft=next_draft, reason="applied", receipt=receipt)


def undo_adoption(draft: ResumeDraft, receipt: AdoptionReceipt) -> TransitionResult:
    """Restore pre-adoption text only if no subsequent manual edits occurred."""
    if draft.revision != receipt.applied_revision:
        return TransitionResult(ok=False, draft=draft, reason="undo_invalidated_by_edit")
    for section_id, adopted_text in receipt.adopted_texts:
        if draft.sections.get(section_id) != adopted_text:
            return TransitionResult(ok=False, draft=draft, reason="adopted_text_changed")

    restored = dict(draft.sections)
    for section_id, previous_text in receipt.previous_texts:
        restored[section_id] = previous_text
    next_draft = ResumeDraft(sections=restored, revision=draft.revision + 1)
    return TransitionResult(ok=True, draft=next_draft, reason="undone")


def main() -> None:
    draft = create_fictional_draft()
    print(f"[init] rev={draft.revision} summary={draft.sections['summary']!r}")

    stale_batch = propose_suggestions(
        draft,
        {"summary": "Coordinated campus reading-group schedules and archived attendance logs."},
    )
    draft = edit_section(
        draft,
        "summary",
        "Led weekly campus reading-group check-ins and summarized discussion notes.",
    )
    stale_attempt = apply_suggestions(draft, stale_batch)
    print(
        f"[stale apply] ok={stale_attempt.ok} reason={stale_attempt.reason} "
        f"rev={stale_attempt.draft.revision}"
    )

    fresh_batch = propose_suggestions(
        draft,
        {"summary": "Coordinated weekly campus reading-group check-ins and concise recaps."},
    )
    adopted = apply_suggestions(draft, fresh_batch)
    assert adopted.ok and adopted.receipt is not None
    print(
        f"[fresh apply] ok={adopted.ok} reason={adopted.reason} "
        f"rev={adopted.draft.revision}"
    )

    edited_after = edit_section(
        adopted.draft,
        "project",
        "Maintained a static search index for fictional study notes.",
    )
    undo_attempt = undo_adoption(edited_after, adopted.receipt)
    print(
        f"[undo after edit] ok={undo_attempt.ok} reason={undo_attempt.reason} "
        f"rev={undo_attempt.draft.revision}"
    )


if __name__ == "__main__":
    main()

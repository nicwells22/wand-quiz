"""Scoring and wand-assignment logic (Technical Document, Section 7A).

This is the authoritative computation. It must run server-side and must never
trust client-provided results. Given a full set of answers it deterministically
produces the wand's four attributes.
"""
from __future__ import annotations

from dataclasses import dataclass, asdict

from . import quiz_data as qd


@dataclass
class WandResult:
    length: str
    wood: str
    core: str
    flexibility: str
    scores: dict[str, int]
    final_question_id: str

    def as_dict(self) -> dict:
        return asdict(self)


class ScoringError(ValueError):
    """Raised when the submitted answers are invalid/incomplete."""


def _answer_map(question: dict) -> dict[str, dict]:
    return {a["key"]: a for a in question["answers"]}


def compute_scores(answers: dict[str, str]) -> dict[str, int]:
    """Step 1: sum category points from Q1-Q6."""
    scores = {c: 0 for c in qd.CATEGORIES}
    for q in qd.CORE_QUESTIONS:
        if q.get("length"):
            continue  # Q7 is length, not scored here
        chosen = answers.get(q["id"])
        if chosen is None:
            raise ScoringError(f"Missing answer for {q['id']}.")
        amap = _answer_map(q)
        if chosen not in amap:
            raise ScoringError(f"Invalid answer '{chosen}' for {q['id']}.")
        for category in amap[chosen]["scores"]:
            scores[category] += 1
    return scores


def determine_length(answers: dict[str, str]) -> str:
    """Step 2: length from Q7."""
    q7 = next(q for q in qd.CORE_QUESTIONS if q["id"] == "q7")
    chosen = answers.get("q7")
    amap = _answer_map(q7)
    if chosen not in amap:
        raise ScoringError(f"Invalid or missing answer for q7.")
    return amap[chosen]["length"]


def _sorted_categories(scores: dict[str, int]) -> list[tuple[str, int]]:
    # Sort by score desc, then by fixed category order for stable output.
    return sorted(scores.items(), key=lambda kv: (-kv[1], qd.CATEGORIES.index(kv[0])))


def route_final_question(scores: dict[str, int]) -> str:
    """Step 3: choose the final question from the top two categories.

    Falls back to Q13 on any tie that makes the top-two ambiguous, or when the
    resulting pair is not in the routing table.
    """
    ordered = _sorted_categories(scores)
    # All zero -> ambiguous.
    if ordered[0][1] == 0:
        return qd.FALLBACK_FINAL_QUESTION
    # Ambiguous if 2nd and 3rd are tied (top two not uniquely determined),
    # or if the two highest are tied at the top with a third also tied.
    if ordered[1][1] == ordered[2][1]:
        return qd.FALLBACK_FINAL_QUESTION
    pair = frozenset({ordered[0][0], ordered[1][0]})
    return qd.ROUTING.get(pair, qd.FALLBACK_FINAL_QUESTION)


def determine_wood(final_qid: str, final_answer: str) -> str:
    """Step 4: wood from the selected final question's answer."""
    question = qd.FINAL_QUESTIONS.get(final_qid)
    if question is None:
        raise ScoringError(f"Unknown final question '{final_qid}'.")
    amap = _answer_map(question)
    if final_answer not in amap:
        raise ScoringError(f"Invalid answer '{final_answer}' for {final_qid}.")
    return amap[final_answer]["wood"]


def _highest_category(scores: dict[str, int]) -> str | None:
    """Return the single highest category, or None if tied for highest."""
    ordered = _sorted_categories(scores)
    if ordered[0][1] == 0:
        return None
    if ordered[0][1] == ordered[1][1]:
        return None  # tie for the top
    return ordered[0][0]


def determine_core(scores: dict[str, int]) -> str:
    """Step 5: core from the single highest category."""
    top = _highest_category(scores)
    if top is None:
        return qd.CORE_TIE
    return qd.CORE_BY_CATEGORY[top]


def determine_flexibility(scores: dict[str, int]) -> str:
    """Step 6: flexibility from the single highest category."""
    top = _highest_category(scores)
    if top is None:
        return qd.FLEXIBILITY_TIE
    return qd.FLEXIBILITY_BY_CATEGORY[top]


def assign_wand(answers: dict[str, str]) -> WandResult:
    """Run the full pipeline and return the four wand attributes."""
    scores = compute_scores(answers)
    length = determine_length(answers)
    # Routing is always recomputed here; the client's stated final question
    # (answers["final_question_id"]) is only a display hint and is not trusted.
    final_qid = route_final_question(scores)

    final_answer = answers.get("final_answer")
    if not final_answer:
        raise ScoringError("Missing answer for the final question.")
    wood = determine_wood(final_qid, final_answer)
    core = determine_core(scores)
    flexibility = determine_flexibility(scores)

    return WandResult(
        length=length,
        wood=wood,
        core=core,
        flexibility=flexibility,
        scores=scores,
        final_question_id=final_qid,
    )

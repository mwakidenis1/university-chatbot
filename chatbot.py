"""Local-first chatbot responses for Meru University of Science and Technology."""

import re
from difflib import SequenceMatcher

from database import get_knowledge_entries

_KNOWLEDGE_BASE = [
    {
        "question": "programmes",
        "keywords": "program programmes courses degrees study options admissions",
        "answer": (
            "For the current list of programmes at Meru University of Science and "
            "Technology (MUST), check the official university website at "
            "https://www.must.ac.ke/ or contact the relevant school. Programme "
            "availability and entry requirements can change by intake."
        ),
    },
    {
        "question": "fees",
        "keywords": "fee fees cost tuition payment finance charges",
        "answer": (
            "Fees depend on the programme and student category. Please use the "
            "latest official fee structure from https://www.must.ac.ke/ or confirm "
            "with MUST's Finance Office before making a payment."
        ),
    },
    {
        "question": "intake",
        "keywords": "intake admission application dates deadline semester joining",
        "answer": (
            "Intake dates and application deadlines may change. Check the current "
            "admissions notices at https://www.must.ac.ke/ or contact MUST "
            "Admissions for the next available intake."
        ),
    },
    {
        "question": "course",
        "keywords": "course unit curriculum units subjects timetable outline",
        "answer": (
            "Course units and schedules depend on your programme and year of "
            "study. Check your school's current curriculum or contact your "
            "department for the official course outline."
        ),
    },
    {
        "question": "computer science",
        "keywords": "computer computing ict information technology technology",
        "answer": (
            "For computing-related programmes, entry requirements, and current "
            "course units, confirm the details with the relevant MUST school at "
            "https://www.must.ac.ke/."
        ),
    },
]


def _normalize(text):
    return " ".join(re.findall(r"[a-z0-9]+", text.lower()))


def _entry_score(message, entry):
    message_words = set(message.split())
    aliases = [entry.get("question", ""), entry.get("keywords", "")]
    best_score = 0.0

    for alias in aliases:
        normalized_alias = _normalize(alias)
        if not normalized_alias:
            continue
        if normalized_alias in message:
            best_score = max(best_score, 1.0)
            continue

        alias_words = normalized_alias.split()
        overlap = sum(
            1
            for alias_word in alias_words
            if any(
                SequenceMatcher(None, alias_word, message_word).ratio() >= 0.78
                for message_word in message_words
            )
        )
        if alias_words:
            best_score = max(best_score, overlap / len(alias_words))
        best_score = max(
            best_score,
            SequenceMatcher(None, message, normalized_alias).ratio(),
        )

    return best_score


def get_response(message: str) -> str:
    """Find a best-fit response using MySQL entries and the local fallback."""
    normalized_message = _normalize(message)
    if not normalized_message:
        return "Please enter a question about programmes, fees, intakes, or courses."

    entries = get_knowledge_entries() + _KNOWLEDGE_BASE
    best_entry = max(entries, key=lambda entry: _entry_score(normalized_message, entry))
    if _entry_score(normalized_message, best_entry) < 0.32:
        return (
            "I don't have a reliable answer for that yet. Please ask about "
            "programmes, fees, intakes, or courses, or check https://www.must.ac.ke/."
        )
    return best_entry["answer"]

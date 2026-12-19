"""Pure prospectus-backed intent scoring and response generation."""

import re
from difflib import SequenceMatcher
from typing import Mapping, Optional, Sequence

from knowledge_base import (
    PROGRAMME_CATALOGUE,
    PROSPECTUS_FACTS,
    QUERY_ALIASES,
    SOURCE_YEAR,
)

_KNOWLEDGE_BASE = [
    {
        "question": "programmes",
        "aliases": [
            "courses",
            "courses offered",
            "programme list",
            "course list",
        ],
        "keywords": "program programmes courses degrees study options admissions",
        "answer": (
            f"The MUST {SOURCE_YEAR} prospectus includes undergraduate, master's, "
            "doctoral, postgraduate diploma, TVET diploma and certificate, and "
            "professional short-course options across Agriculture and Food "
            "Science, Business and Economics, Computing and Informatics, "
            "Engineering and Architecture, Education, Health Sciences, Nursing, "
            "and Pure and Applied Sciences. Ask by school or study level for "
            "the matching programme list. Confirm current availability at "
            "https://www.must.ac.ke/."
        ),
    },
    {
        "question": "fees",
        "keywords": "fee fees cost tuition payment finance charges",
        "answer": PROSPECTUS_FACTS["fees"],
    },
    {
        "question": "intake",
        "keywords": "intake admission application dates deadline semester joining",
        "answer": PROSPECTUS_FACTS["intakes"]
        + " Check https://www.must.ac.ke/ for current dates.",
    },
    {
        "question": "course units",
        "aliases": ["unit outline", "curriculum"],
        "keywords": "course unit curriculum units subjects timetable outline",
        "answer": (
            f"The supplied {SOURCE_YEAR} prospectus lists programmes and "
            "admission details, but not semester-by-semester course-unit "
            "outlines. Ask for a programme from the prospectus catalogue, then "
            "confirm its current unit outline with the relevant MUST school."
        ),
    },
    {
        "question": "computer science",
        "aliases": [
            "computer sci",
            "bsc computer science",
            "bachelor computer science",
            "bachelor courses",
        ],
        "keywords": "computer computing ict information technology technology",
        "answer": (
            "The 2025-2026 MUST prospectus lists these School of Computing and "
            "Informatics undergraduate programmes: BSc Computer Science, BSc "
            "Computer Technology, BSc Data Science, BSc Computer Security and "
            "Forensics, BSc Information Technology, BSc Information Science, "
            "and Bachelor of Business Information Technology. For BSc Computer "
            "Science, it lists a minimum KCSE mean grade of C+ with at least C "
            "(plain) in Mathematics, English, and Physics/Physical Science, or "
            "a credit pass in a Diploma in Computer Science, IT, or a related "
            "field from KNEC or an equivalent institution. Confirm current "
            "offerings and requirements at https://www.must.ac.ke/."
        ),
    },
    {
        "question": "computer science masters",
        "aliases": [
            "master computer science",
            "msc computer science",
            "postgraduate computing",
        ],
        "keywords": "master masters postgraduate MSc",
        "answer": (
            "The 2025-2026 MUST prospectus lists MSc Computer Science, MSc "
            "Information Technology, MSc Data Science, and MSc Information "
            "Security and Audit in the School of Computing and Informatics. "
            "For MSc Computer Science, it lists a relevant bachelor's degree "
            "with Upper Second Class Honours, or Lower Second Class Honours "
            "with three years of research experience or five years of relevant "
            "post-qualification work experience. Confirm current requirements "
            "at https://www.must.ac.ke/."
        ),
    },
    {
        "question": "computer science diploma or certificate",
        "aliases": [
            "dip computer science",
            "diploma computer science",
            "cert computer science",
            "certificate computer science",
        ],
        "keywords": "diploma certificate dip cert",
        "answer": (
            "The prospectus lists Diploma programmes in Information "
            "Communication Technology, Information Technology, and Information "
            "Science, plus a Certificate in Information Technology. It also "
            "accepts a credit pass in a Diploma in Computer Science, IT, or a "
            "related field as an alternative entry route to BSc Computer Science. "
            "Confirm current offerings at https://www.must.ac.ke/."
        ),
    },
    {
        "question": "computer science fees",
        "aliases": ["computer science fee", "bsc fees", "msc fees"],
        "keywords": "fee fees tuition cost charges",
        "answer": (
            "The 2025-2026 prospectus lists tuition of Ksh. 45,000 per semester "
            "for the undergraduate programme section and Ksh. 60,000 per semester "
            "for the master's programme section. These are prospectus figures, "
            "not a guarantee of current total fees; confirm the latest programme "
            "fee structure with MUST at https://www.must.ac.ke/."
        ),
    },
    {
        "question": "intake dates",
        "aliases": ["next intake", "application intake"],
        "keywords": "intakes January May September",
        "answer": PROSPECTUS_FACTS["intakes"]
        + " Check https://www.must.ac.ke/ for current application dates.",
    },
    {
        "question": "campuses",
        "aliases": ["location", "where is MUST", "where is the university"],
        "keywords": "campus location address Meru Nchiru Hart Towers Marimba",
        "answer": PROSPECTUS_FACTS["campuses"],
    },
    {
        "question": "application",
        "aliases": ["how to apply", "application fee", "apply online"],
        "keywords": "application apply admission form admissions",
        "answer": PROSPECTUS_FACTS["application"],
    },
]

_LEVEL_ALIASES = {
    "undergraduate": ["bachelor courses", "undergraduate courses", "degree courses"],
    "masters": ["master courses", "masters courses", "postgraduate courses"],
    "doctoral": ["phd programmes", "doctoral programmes", "doctorate courses"],
    "postgraduate diploma": ["postgraduate diploma courses", "pgde"],
    "diploma": ["diploma courses", "tvet diploma"],
    "certificate": ["certificate courses", "tvet certificate"],
    "professional": ["short courses", "professional courses"],
}


def _normalize(text):
    return " ".join(re.findall(r"[a-z0-9]+", text.lower()))


def _normalize_query(text):
    normalized = _normalize(text)
    for alias, replacement in sorted(
        QUERY_ALIASES.items(), key=lambda item: len(item[0]), reverse=True
    ):
        normalized = re.sub(
            rf"\b{re.escape(alias)}\b",
            replacement,
            normalized,
        )
    return normalized


def _build_catalogue_entries():
    entries = []
    all_programmes = {}
    for school, levels in PROGRAMME_CATALOGUE.items():
        school_name = school.lower()
        if school_name.startswith("school of "):
            school_name = school_name[len("school of ") :]
        school_words = [
            word
            for word in _normalize(school_name).split()
            if word not in {"and", "courses", "short", "professional"}
        ]
        school_aliases = [
            f"{school_name} courses",
            f"{school_name} programmes",
            *[f"{word} courses" for word in school_words],
            *[f"{word} programmes" for word in school_words],
        ]
        if school == "Professional and short courses":
            school_aliases.extend(["professional courses", "short courses"])

        school_sections = []
        for level, programmes in levels.items():
            school_sections.append(
                f"{level.title()}: {', '.join(programmes)}"
            )
        entries.append(
            {
                "question": f"{school} programmes",
                "intent": "school_programmes",
                "aliases": school_aliases,
                "keywords": school,
                "answer": (
                    f"The MUST {SOURCE_YEAR} prospectus lists these programmes "
                    f"for {school}: "
                    + "; ".join(school_sections)
                    + ". Confirm current availability at https://www.must.ac.ke/."
                ),
            }
        )

        for level, programmes in levels.items():
            all_programmes.setdefault(level, []).extend(programmes)
            entries.append(
                {
                    "question": f"{school} {level} programmes",
                    "intent": f"{level.replace(' ', '_')}_programmes",
                    "aliases": [
                        f"{school_name} {level}",
                        f"{school_name} {level} courses",
                        f"{school_name} {level} options",
                    ],
                    "keywords": f"{school} {level}",
                    "answer": (
                        f"According to the MUST {SOURCE_YEAR} prospectus, "
                        f"{school} lists these {level} programmes: "
                        + ", ".join(programmes)
                        + ". Confirm current availability at https://www.must.ac.ke/."
                    ),
                }
            )
            for programme in programmes:
                entries.append(
                    {
                        "question": programme,
                        "intent": "programme_lookup",
                        "catalogue_kind": "programme",
                        "catalogue_level": level,
                        "catalogue_school": school,
                        "catalogue_title": programme,
                        "aliases": [programme],
                        "keywords": f"{school} {level}",
                        "answer": (
                            f"{programme} is listed under {school} ({level}) "
                            f"in the MUST {SOURCE_YEAR} prospectus. Confirm "
                            "current entry requirements and availability at "
                            "https://www.must.ac.ke/."
                        ),
                    }
                )

    for level, aliases in _LEVEL_ALIASES.items():
        programmes = all_programmes.get(level, [])
        if not programmes:
            continue
        entries.append(
            {
                "question": f"{level} programmes",
                "intent": f"{level.replace(' ', '_')}_programmes",
                "catalogue_level": level,
                "aliases": aliases,
                "keywords": level,
                "answer": (
                    f"The MUST {SOURCE_YEAR} prospectus lists these {level} "
                    "programmes: "
                    + ", ".join(programmes)
                    + ". Ask for a school or programme to narrow the list. "
                    "Confirm current availability at https://www.must.ac.ke/."
                ),
            }
        )
    return entries


_CATALOGUE_ENTRIES = _build_catalogue_entries()
_GREETINGS = {
    "hi",
    "hello",
    "hey",
    "hello there",
    "good morning",
    "good afternoon",
    "good evening",
}


def _entry_score(message, entry):
    message_words = message.split()
    aliases = [entry.get("question", "")]
    aliases.extend(entry.get("aliases", []))
    best_score = 0.0

    for alias in aliases:
        normalized_alias = _normalize(alias)
        if not normalized_alias:
            continue
        alias_words = normalized_alias.split()
        unused_words = list(message_words)
        overlap = 0
        for alias_word in alias_words:
            for index, message_word in enumerate(unused_words):
                if (
                    alias_word == message_word
                    or SequenceMatcher(None, alias_word, message_word).ratio()
                    >= 0.78
                ):
                    overlap += 1
                    unused_words.pop(index)
                    break
        if normalized_alias in message or (
            alias_words and overlap == len(alias_words)
        ):
            best_score = max(best_score, 1.0 + 0.01 * len(alias_words))
        elif alias_words:
            best_score = max(best_score, 0.8 * overlap / len(alias_words))

    keywords = entry.get("keywords", "")
    if isinstance(keywords, str):
        for keyword in _normalize(keywords).split():
            if any(
                keyword == message_word
                or SequenceMatcher(None, keyword, message_word).ratio() >= 0.78
                for message_word in message_words
            ):
                best_score = max(best_score, 0.35)

    return best_score


def _programme_aliases(title):
    normalized = _normalize(title)
    prefixes = (
        "postgraduate diploma in ",
        "bachelor of science in ",
        "bachelor of technology ",
        "bachelor of education in ",
        "bachelor of education ",
        "bachelor of science ",
        "master of science in ",
        "master of education in ",
        "master of education ",
        "master of science ",
        "bachelor of ",
        "master of ",
        "bsc ",
        "msc ",
        "phd ",
        "diploma in ",
        "certificate in ",
    )
    aliases = [normalized]
    for prefix in prefixes:
        if normalized.startswith(prefix):
            short_name = normalized[len(prefix) :]
            if len(short_name.split()) > 1:
                aliases.append(short_name)
            break
    return [alias for alias in aliases if alias]


def _matching_programmes(query):
    levels = (
        "postgraduate diploma",
        "undergraduate",
        "masters",
        "doctoral",
        "diploma",
        "certificate",
        "professional",
    )
    selected_level = next((level for level in levels if level in query), None)
    matches = []
    seen = set()
    for entry in _CATALOGUE_ENTRIES:
        if entry.get("catalogue_kind") != "programme":
            continue
        level = entry.get("catalogue_level")
        if selected_level and level != selected_level:
            continue
        title = entry["catalogue_title"]
        if any(alias in query for alias in _programme_aliases(title)):
            identity = (title, level)
            if identity not in seen:
                seen.add(identity)
                matches.append(entry)
    return matches


def _fee_intent(query, corrected):
    programmes = _matching_programmes(query)
    if not programmes:
        clarification = "Which programme's fees do you want to check?"
        return {
            "response": "Fees vary by programme. I can look up the prospectus guidance.",
            "intent": "fees",
            "confidence": 0.95,
            "corrected": corrected,
            "suggestions": [
                "Fees for BSc Computer Science",
                "Fees for MSc Computer Science",
                "Fees for Diploma in Information Technology",
            ],
            "clarity": clarification,
        }

    if len(programmes) > 1:
        names = [entry["catalogue_title"] for entry in programmes[:4]]
        clarification = "Which programme do you mean: " + ", ".join(names) + "?"
        return {
            "response": "I found several matching programmes and don't want to guess the fee.",
            "intent": "fees",
            "confidence": 0.95,
            "corrected": corrected,
            "suggestions": [f"Fees for {name}" for name in names],
            "clarity": clarification,
        }

    programme = programmes[0]
    level = programme["catalogue_level"]
    title = programme["catalogue_title"]
    fee_guidance = {
        "undergraduate": "Ksh. 45,000 per semester in the prospectus's undergraduate programme section",
        "masters": "Ksh. 60,000 per semester in the prospectus's master's programme section",
        "doctoral": "Ksh. 105,000 per semester in the prospectus's doctoral programme section",
        "diploma": "Ksh. 25,000 per term for TVET diplomas",
        "certificate": "Ksh. 18,000 per term for TVET certificates",
    }
    amount = fee_guidance.get(level)
    if amount is None:
        response = (
            f"The prospectus does not provide a single reference fee for {title}. "
            "Confirm the current fee with MUST."
        )
    else:
        response = (
            f"For {title}, the MUST {SOURCE_YEAR} prospectus shows {amount}. "
            "These are reference tuition amounts; programme charges may vary "
            "and statutory charges are excluded. Confirm the current fee with MUST."
        )
    return {
        "response": response,
        "intent": "fees",
        "confidence": 0.98,
        "corrected": corrected,
        "suggestions": [
            f"Entry requirements for {title}",
            "Show me similar programmes",
            "Next intake",
        ],
        "clarity": None,
    }


def _is_contextual_followup(message, include_level=False):
    normalized = _normalize_query(message)
    if _matching_programmes(normalized):
        return False
    followup_prefixes = (
        "and for ",
        "and what ",
        "how much",
        "how long",
        "what about",
        "what are the requirements",
        "what is the fee",
        "show me similar",
        "tell me more",
    )
    followup_words = {
        "it",
        "its",
        "that",
        "this",
        "they",
        "those",
        "them",
    }
    return (
        (include_level and normalized in _LEVEL_ALIASES)
        or (include_level and normalized == "computer")
        or normalized.startswith(followup_prefixes)
        or normalized in {
            "fee",
            "fees",
            "cost",
            "duration",
            "requirement",
            "requirements",
        }
        or bool(followup_words.intersection(normalized.split()))
    )


def _add_conversation_context(message, context):
    if not context or not _is_contextual_followup(message, include_level=True):
        return message

    for turn in reversed(context[-8:]):
        if not isinstance(turn, Mapping):
            continue
        if turn.get("role") != "user":
            continue
        previous_message = turn.get("content")
        if not isinstance(previous_message, str) or not previous_message.strip():
            continue
        if _is_contextual_followup(previous_message):
            continue
        return f"{previous_message[:300]} {message}"
    return message


def _result(
    response,
    intent,
    confidence,
    corrected=None,
    suggestions=None,
    clarity=None,
):
    return {
        "response": response,
        "intent": intent,
        "confidence": round(max(0.0, min(1.0, confidence)), 2),
        "corrected": corrected,
        "suggestions": suggestions or [],
        "clarity": clarity,
    }


def _default_suggestions():
    return [
        "BSc programmes",
        "Master's programmes",
        "TVET diplomas",
        "Fees and intakes",
    ]


def _intent_result(
    response,
    intent,
    confidence,
    corrected=None,
    suggestions=None,
    clarity=None,
):
    return {
        "response": response,
        "intent": intent,
        "confidence": confidence,
        "corrected": corrected,
        "suggestions": suggestions or _default_suggestions(),
        "clarity": clarity,
    }


def _entry_suggestions(entry):
    if entry.get("catalogue_kind") == "programme":
        title = entry["catalogue_title"]
        return [
            f"What about fees for {title}?",
            f"What are the entry requirements for {title}?",
            "Show me similar programmes",
        ]
    return [
        "What are the entry requirements?",
        "What about the fees?",
        "Show me similar programmes",
    ]


def infer_intent(
    message: str,
    context: Optional[Sequence[Mapping[str, str]]] = None,
    extra_entries: Optional[Sequence[Mapping[str, str]]] = None,
) -> dict:
    """Score intent and return a deterministic match or a clarifying prompt."""
    original_normalized = _normalize(message)
    corrected_query = _normalize_query(message)
    corrected = (
        corrected_query
        if corrected_query and corrected_query != original_normalized
        else None
    )
    lookup_message = _add_conversation_context(message, context)
    normalized_message = _normalize_query(lookup_message)

    if not normalized_message:
        return _intent_result(
            "Please enter a question about programmes, fees, intakes, or courses.",
            "empty_message",
            1.0,
            suggestions=_default_suggestions(),
            clarity="What would you like to know about MUST?",
        )

    if normalized_message in _GREETINGS:
        return _intent_result(
            "Hi! Welcome to the Meru University Chatbot. What can I help you find "
            "today? I can answer questions about programmes, fees, entry "
            "requirements, intakes, and campuses.",
            "greeting",
            1.0,
            corrected,
            [
                "BSc programmes",
                "Fees for BSc Computer Science",
                "Next intake",
                "MUST campuses",
            ],
        )

    if any(token in normalized_message.split() for token in ("fees", "tuition", "cost", "charges")):
        return _fee_intent(normalized_message, corrected)

    if normalized_message == "computer":
        clarification = (
            "Which computing area do you mean: Computer Science, Computer "
            "Technology, or Information Technology?"
        )
        return _intent_result(
            "I interpreted your shorthand as computer-related programmes.",
            "clarification",
            0.62,
            corrected,
            ["Computer Science programmes", "Computer Technology", "Information Technology"],
            clarification,
        )

    if normalized_message in _LEVEL_ALIASES:
        for entry in _CATALOGUE_ENTRIES:
            if entry.get("question") == f"{normalized_message} programmes":
                return _intent_result(
                    entry["answer"],
                    entry["intent"],
                    1.0,
                    corrected,
                    ["Entry requirements", "What about the fees?", "Next intake"],
                )

    entries = _KNOWLEDGE_BASE + _CATALOGUE_ENTRIES
    if extra_entries:
        entries += [
            dict(entry)
            for entry in extra_entries
            if isinstance(entry, Mapping) and isinstance(entry.get("answer"), str)
        ]
    scored_entries = [
        (_entry_score(normalized_message, entry), entry) for entry in entries
    ]
    confidence, best_entry = max(scored_entries, key=lambda item: item[0])
    confidence = min(confidence, 1.0)
    if confidence < 0.32:
        return _intent_result(
            f"I couldn't match that to the MUST {SOURCE_YEAR} prospectus dictionary.",
            "clarification",
            confidence,
            corrected,
            _default_suggestions(),
            "Which programme, school, or study level do you mean?",
        )

    intent = best_entry.get("intent") or _normalize(
        best_entry.get("question", "prospectus_lookup")
    ).replace(" ", "_")
    clarity = None
    if confidence < 0.55:
        question = best_entry.get("question", "that topic")
        clarity = f"Did you mean {question}, or should I narrow it by school or level?"
        intent = "clarification"
    return _intent_result(
        best_entry["answer"],
        intent,
        confidence,
        corrected,
        _entry_suggestions(best_entry),
        clarity,
    )


def think(
    message: str,
    context: Optional[Sequence[Mapping[str, str]]] = None,
    extra_entries: Optional[Sequence[Mapping[str, str]]] = None,
) -> dict:
    """Return a pure, deterministic answer using only the supplied inputs and catalogue."""
    inferred = infer_intent(message, context=context, extra_entries=extra_entries)
    return _result(
        inferred["response"],
        inferred["intent"],
        inferred["confidence"],
        inferred["corrected"],
        inferred["suggestions"],
        inferred["clarity"],
    )


def get_response(message: str) -> str:
    """Compatibility helper for callers that only need the response text."""
    return think(message)["response"]

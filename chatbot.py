
from database import create_connection

CONTACT_INFO = (
    "\n\nMeru University of Science & Technology\n"
    "Call: +254 712524293  |  0799 529 958  |  0799 529 959\n"
    "Admissions: 0706 364 687\n"
    "Email: info@must.ac.ke | admission@must.ac.ke\n"
    "Web: www.must.ac.ke  |  Online: admission.must.ac.ke\n"
    "P.O. Box 972-60200, Meru, Kenya\n"
    "Main Campus (Nchiru) - 15 km from Meru Town along Meru-Maua Highway\n"
    "Meru Town Campus - Hart Towers  |  Marimba Learning Centre - Meru\n"
)

# ---------------------------------------------------------------------------
# Hardcoded knowledge base (from MUST 2025-2026 prospectus + website content).
# Used when the database is unavailable or has no matching answer.
# ---------------------------------------------------------------------------
KNOWLEDGE = [
    {
        "keywords": ["contact", "call", "email", "phone", "address", "reach", "where", "location"],
        "response": (
            "You can reach Meru University of Science & Technology at:\n"
            "Call: +254 712524293  |  0799 529 958  |  0799 529 959\n"
            "Admissions: 0706 364 687\n"
            "Email: info@must.ac.ke  |  admission@must.ac.ke\n"
            "Web: www.must.ac.ke\n"
            "P.O. Box 972-60200, Meru, Kenya\n"
            "Main Campus (Nchiru) - 15 km from Meru Town along the Meru-Maua Highway\n"
            "Meru Town Campus - Hart Towers  |  Marimba Learning Centre - Meru"
        ),
    },
    {
        "keywords": ["intake", "january", "may", "september", "admission period", "when"],
        "response": (
            "MUST Main Campus, Meru Town Campus (Hart Towers) and Marimba Learning Centre "
            "intakes are in January, May and September of every year."
        ),
    },
    {
        "keywords": ["programmes", "programs", "courses", "offer", "study", "what"],
        "response": (
            "MUST offers programmes across these schools:\n"
            "- School of Agriculture and Food Science (SAFS)\n"
            "- School of Business and Economics (SBE)\n"
            "- School of Computing and Informatics (SCI)\n"
            "- School of Engineering and Architecture (SEA)\n"
            "- School of Education (SEd)\n"
            "- School of Health Sciences (SHS)\n"
            "- School of Nursing (SoN)\n"
            "- School of Pure and Applied Sciences (SPAS)\n"
            "- Technical and Vocational Education and Training (TVET)\n\n"
            "Ask me about a specific school or programme for details."
        ),
    },
    {
        "keywords": ["sci", "computing", "informatics", "school of computing"],
        "response": (
            "School of Computing and Informatics (SCI) offers:\n\n"
            "Postgraduate: Ph.D. in Computer Science, Masters in Computer Science, "
            "MSc Information Technology, MSc Data Science.\n"
            "Undergraduate: BSc Computer Science, BSc Computer Technology, BSc Information Science, "
            "BSc Business Information Technology, BSc Information Technology, BSc Computer Security & Forensics, "
            "BSc Data Science, Bachelor of Communication and Journalism.\n"
            "Professional/Short: ICDL, Huawei HCIA, Cisco CCNA/CCNP, Certificate in CCTV Installation."
        ),
    },
    {
        "keywords": ["phd", "doctor of philosophy", "computer science"],
        "response": (
            "Ph.D. in Computer Science:\n"
            "Relevant Master's degree of MUST or an equivalent recognized by MUST Senate.\n"
            "Duration: 3 years  |  Mode: Fulltime/Weekend  |  Campus: Meru Town Campus (Hart Towers)\n"
            "Tuition: Ksh. 105,000 per semester."
        ),
    },
    {
        "keywords": ["masters", "msc", "master of science", "computer science", "information technology", "data science"],
        "response": (
            "SCI Masters programmes (2 years, Fulltime/Weekend, Meru Town Campus - Hart Towers):\n"
            "- Masters in Computer Science\n"
            "- MSc Information Technology\n"
            "- MSc Data Science\n"
            "Tuition: Ksh. 60,000 per semester.\n\n"
            "Entry: Bachelor's degree with at least Second Class Honours (Upper Division) in a relevant course, "
            "OR Lower Division with 3 years research experience OR 5 years relevant work experience."
        ),
    },
    {
        "keywords": ["sci", "computing", "informatics", "school of computing"],
        "response": (
            "School of Computing and Informatics (SCI) offers:\n\n"
            "Postgraduate: Ph.D. in Computer Science, Masters in Computer Science, "
            "MSc Information Technology, MSc Data Science.\n"
            "Undergraduate: BSc Computer Science, BSc Computer Technology, BSc Information Science, "
            "BSc Business Information Technology, BSc Information Technology, BSc Computer Security & Forensics, "
            "BSc Data Science, Bachelor of Communication and Journalism.\n"
            "Professional/Short: ICDL, Huawei HCIA, Cisco CCNA/CCNP, Certificate in CCTV Installation."
        ),
    },
    {
        "keywords": ["bsc computer science", "bsc computer technology", "bsc information science", "bsc information technology", "bsc business information technology", "bsc computer security", "bsc data science", "communication and journalism"],
        "response": (
            "SCI Undergraduate programmes (8 semesters, Full-time, Main Campus Nchiru):\n"
            "- BSc Computer Science\n"
            "- BSc Computer Technology\n"
            "- BSc Information Science\n"
            "- BSc Business Information Technology\n"
            "- BSc Information Technology\n"
            "- BSc Computer Security & Forensics\n"
            "- BSc Data Science\n"
            "- Bachelor of Communication and Journalism\n"
            "Tuition: Ksh. 45,000 per semester.\n\n"
            "Entry (most): KCSE mean grade C+ with at least C in Mathematics, English and Physics/Physical Science, "
            "OR Credit pass in a relevant Diploma from KNEC."
        ),
    },
    {
        "keywords": ["data science"],
        "response": (
            "BSc Data Science entry: KCSE Mean Grade C+ and above, with at least C+ in Mathematics and C (plain) "
            "in any two of Chemistry, Physics/Physical Sciences, Biology/Biological Sciences. "
            "OR holder of a relevant diploma with a Credit pass.\n"
            "MSc Data Science: 2 years, Ksh. 60,000 per semester."
        ),
    },
    {
        "keywords": ["communication", "journalism"],
        "response": (
            "Bachelor of Communication and Journalism entry:\n"
            "KCSE aggregate C+ with C in English, OR K.A.C.E with two principal passes and credit in English, "
            "OR a Diploma in Communication/Journalism (Credit/Distinction may enter second year).\n"
            "Duration: 8 semesters  |  Campus: Main Campus (Nchiru)  |  Tuition: Ksh. 45,000 per semester."
        ),
    },
    {
        "keywords": ["short course", "icdl", "huawei", "cisco", "ccna", "ccnp", "cctv", "professional"],
        "response": (
            "SCI Professional and Short Courses:\n"
            "- ICDL (International Certification of Digital Literacy) - Ksh. 16,000\n"
            "- Huawei Certifications HCIA-Datacom / HCIA-Security - Ksh. 25,000\n"
            "- Cisco Certification CCNA, CCNP - Ksh. 10,000 per module\n"
            "- Certificate in CCTV Installation - Ksh. 20,000 (KCSE D+ or equivalent, 1 week)\n"
            "Mode: Fulltime/Part time/weekend/Online  |  Campus: Main/Town"
        ),
    },
    {
        "keywords": ["agriculture", "safs", "school of agriculture", "bsc agriculture", "bsc horticulture", "bsc food science", "bsc animal health", "bsc agribusiness"],
        "response": (
            "School of Agriculture and Food Science (SAFS) degree programmes:\n\n"
            "Undergraduate (8 semesters, Full-time/Weekend, Main Campus Nchiru, tuition Ksh. 45,000/semester):\n"
            "- BSc Agriculture: KCSE C+ with C in Biology, Chemistry, Mathematics/Physics/Geography, and C in English/Kiswahili, OR Diploma in Agriculture/Horticulture/Biology from KNEC.\n"
            "- BSc Horticulture: KCSE C+ with C in Chemistry, Biology, Mathematics/Physics, and C in English/Kiswahili, OR Diploma in Food Science/Nutrition.\n"
            "- BSc Food Science and Technology: KCSE C+ with C in Chemistry, Biology, Mathematics/Physics, and C in English/Kiswahili.\n"
            "- BSc Animal Health and Production: KCSE C+ with C in Biology, Chemistry, Mathematics, and C in English/Kiswahili, OR Diploma in Animal Health/Agriculture.\n"
            "- BSc Agribusiness Management: KCSE C+.\n\n"
            "Postgraduate:\n"
            "- MSc Horticulture / MSc Food Science and Technology / MSc Agriculture: 2 years, Weekend/Evening, Meru Town Campus (Hart Towers), Ksh. 60,000/semester.\n"
            "- PhD Agricultural Science / PhD Food Science: 3 years, Main Campus (Nchiru), Ksh. 105,000/semester.\n"
        ),
    },
    {
        "keywords": ["business", "sbe", "school of business", "bcom", "bsc finance", "bsc economics", "bsc human resource", "mba", "bachelor of commerce"],
        "response": (
            "School of Business and Economics (SBE) degree programmes:\n\n"
            "Undergraduate (8 semesters, Full-time/Weekend, Main Campus Nchiru & Meru Town Campus, tuition Ksh. 45,000/semester):\n"
            "- Bachelor of Commerce (BCom)\n"
            "- BSc Finance: KCSE C+ with C in Mathematics and English.\n"
            "- BSc Human Resource Management\n"
            "- BSc Economics and Statistics: KCSE C+ with C in Mathematics and English.\n"
            "- BSc Business Administration\n"
            "- BSc Procurement and Logistics Management\n"
            "- BSc Applied Accounting\n"
            "- BSc E-Commerce\n\n"
            "Postgraduate:\n"
            "- MBA / MSc Entrepreneurship / MSc Finance / MSc Supply Chain Management: 2 years, Weekend/Evening, Ksh. 60,000/semester. Entry: Bachelor's with Upper Second Class, OR Lower Second with 2-3 years experience.\n"
            "- PhD Business Management: 3 years, Ksh. 105,000/semester.\n\n"
            "Professional (6 months, Full-time/Evening, Nchiru/Hart Towers):\n"
            "- CPA/CPS Sections I-VI: Ksh. 14,000-16,000 per section.\n"
            "- CIFA Sections I-VI: Ksh. 14,000-16,000 per section.\n"
            "- CAMS: Ksh. 12,000 (KCSE D+ and above).\n"
            "- APS-K Levels: Ksh. 20,000 per level.\n"
        ),
    },
    {
        "keywords": ["engineering", "sea", "school of engineering", "btech", "bachelor of technology", "civil engineering", "mechanical engineering", "electrical engineering"],
        "response": (
            "School of Engineering and Architecture (SEA) degree programmes:\n\n"
            "Undergraduate:\n"
            "- Bachelor of Technology (Electrical and Electronic Engineering)\n"
            "- Bachelor of Technology (Mechanical Engineering)\n"
            "- Bachelor of Technology (Civil Engineering)\n"
            "Entry: KCSE C+ with cluster subjects Mathematics, Physics, Chemistry, Biology/Group III/IV/V; OR A-Levels with 2 principal passes in Maths and Physics; OR Credit pass KNEC Diploma in relevant Engineering.\n"
            "Duration: 4 semesters  |  Mode: Full-time/Part-time/Weekend  |  Campus: Main Campus (Nchiru)  |  Tuition: Ksh. 60,000/semester.\n\n"
            "TVET Diplomas also available: Civil Engineering, Electrical Engineering, Mechanical Engineering, Automotive Engineering, Building Technician, Construction Management, Water & Sanitation, Welding & Fabrication (KCSE C-)."
        ),
    },
    {
        "keywords": ["education", "sed", "school of education", "bed", "bachelor of education", "pgde", "med"],
        "response": (
            "School of Education (SEd) degree programmes:\n\n"
            "Undergraduate (8 semesters, Full-time/Weekend, Nchiru & Hart Towers, tuition Ksh. 45,000/semester):\n"
            "- Bachelor of Education (Science): KCSE C+ with C in English/Kiswahili and C+ in two teaching subjects (Maths, Physics, Chemistry, Biology, Agriculture).\n"
            "- Bachelor of Education (Arts): KCSE C+ with C in English/Kiswahili and C+ in two teaching subjects (English, Literature, Maths, Geography, History, CRE, Business, Computer, PE, Music).\n"
            "- Bachelor of Education in Technology (Civil / Electrical and Electronics / Mechanical Engineering).\n\n"
            "Postgraduate:\n"
            "- Post Graduate Diploma in Education (PGDE): 2 semesters, Full-time/Part-time/Weekend, Nchiru, Ksh. 60,000/semester. Entry: BEd Science/Arts/Agricultural Education.\n"
            "- MEd Planning and Economics / MEd Management and Leadership: 3 years Part-time/Weekend, Nchiru, Ksh. 105,000/semester.\n"
            "- PhD Education: 3 years.\n"
        ),
    },
    {
        "keywords": ["health", "shs", "school of health sciences", "bsc public health", "bsc clinical medicine", "bsc medical laboratory", "bsc environmental science", "epidemiology"],
        "response": (
            "School of Health Sciences (SHS) degree programmes:\n\n"
            "Undergraduate (8 semesters, Full-time, Main Campus Nchiru, tuition Ksh. 45,000/semester):\n"
            "- BSc Public Health: KCSE C+ aggregate with C+ in Biology/Chemistry/Maths/Physics and English/Kiswahili.\n"
            "- BSc Community Health and Development: KCSE C+ with C+ in Biology and Chemistry, C in English/Kiswahili and Maths/Physics.\n"
            "- BSc Clinical Medicine and Community Health: KCSE C+ with C+ in Biology, Chemistry, English/Kiswahili, Maths/Physics.\n"
            "- BSc Medical Laboratory Sciences: KCSE C+ with C in Biology, Chemistry, English/Kiswahili, Maths/Physics.\n"
            "- BSc Medical Microbiology\n"
            "- BSc Health Records and Information Management: KCSE C+ with cluster C+ in Biology, Chemistry, Maths/Physics, English/Kiswahili, OR Diploma in Clinical Medicine.\n\n"
            "Postgraduate:\n"
            "- MSc Medical Education / MSc Epidemiology / MSc Public Health / MSc Medical Microbiology: 2 years Part-time/Weekend, Hart Towers, Ksh. 60,000/semester.\n"
            "- PhD Epidemiology / PhD Public Health / PhD Molecular Medicine: 3 years Part-time/Weekend, Nchiru, Ksh. 105,000/semester.\n"
        ),
    },
    {
        "keywords": ["nursing", "son", "school of nursing", "bsc nursing", "bsc midwifery", "bsc health systems management", "bsc human nutrition"],
        "response": (
            "School of Nursing (SoN) degree programmes:\n\n"
            "Undergraduate:\n"
            "- BSc Nursing: KCSE C+ with C+ in Maths/Physics, English/Kiswahili, Chemistry, Biology/Biological Science. Duration: 8 semesters, Full-time, Nchiru, Ksh. 45,000/semester.\n"
            "- BSc Midwifery: KCSE C+ with C in Biology and C in Maths and English/Kiswahili, OR Diploma in Health Records.\n"
            "- BSc Health Systems Management: KCSE C+ with C+ in Chemistry/Physical Sciences and English/Kiswahili, C in Maths/Physics and Biology.\n"
            "- BSc Human Nutrition and Dietetics: KCSE C+ with C+ in Chemistry/Physical Sciences and English/Kiswahili, C in Maths/Physics and Biology, OR Diploma in Nutrition.\n\n"
            "Postgraduate:\n"
            "- MSc Nursing: 2 years Part-time/Weekend, Hart Towers, Ksh. 60,000/semester.\n"
            "- BSc Nursing - Upgrading Programme: 2.5 years, Full-time intensive (blended), Nchiru.\n"
        ),
    },
    {
        "keywords": ["science", "spas", "school of pure and applied sciences", "bsc mathematics", "bsc physics", "bsc chemistry", "bsc biology", "bsc statistics", "bsc environmental science", "bsc biotechnology", "bsc biochemistry"],
        "response": (
            "School of Pure and Applied Sciences (SPAS) degree programmes:\n\n"
            "Undergraduate (8 semesters, Full-time, Main Campus Nchiru, tuition Ksh. 45,000/semester):\n"
            "- BSc Mathematics: KCSE C+ with B- in Maths and C+ in English/Kiswahili.\n"
            "- BSc Physics: KCSE C+ with C+ in Physics and C in Maths.\n"
            "- BSc Chemistry: KCSE C+ with C+ in Chemistry and C in Maths.\n"
            "- BSc Biology (options: Biochemistry, Biotechnology, Microbiology, Entomology, Parasitology, Plant Sciences)\n"
            "- BSc Statistics: KCSE C+ with B- in Maths and C+ in English/Kiswahili.\n"
            "- BSc Actuarial Science\n"
            "- BSc Mathematics and Computer Science\n"
            "- BSc Environmental Science and Resource Management: KCSE B- and C in Maths, plus two of Chemistry/Biology.\n"
            "- BSc Biotechnology / BSc Biochemistry\n\n"
            "Postgraduate:\n"
            "- MSc Applied Mathematics / MSc Pure Mathematics / MSc Physics / MSc Chemistry / MSc Molecular Biology / MSc Entomology / MSc Environmental Science and Resource Management: 2 years.\n"
            "- MSc Applied Statistics: 2 semesters, Ksh. 60,000/semester.\n"
            "- PhD Mathematics / PhD Physics / PhD Chemistry / PhD Entomology: 3 years, Ksh. 105,000/semester.\n"
        ),
    },
    {
        "keywords": ["tvet", "diploma", "certificate", "vocational"],
        "response": (
            "MUST TVET programmes (Main Campus Nchiru, Meru Town Campus Hart Towers, Marimba Learning Centre):\n"
            "Diplomas (KCSE C- or equivalent): Agriculture, Agripreneurship, Agricultural Extension, Animal Health, "
            "Food Science, Horticulture, Business Administration, Business Management, HR Management, Marketing, "
            "Project Management, Purchasing & Supplies, Sales & Marketing, Social Work, Supply Chain Management, "
            "ICT, Information Science, Information Technology, Automotive Engineering, Building Technician, "
            "Civil Engineering, Construction Management, Electrical Engineering, Mechanical Engineering, "
            "Mechatronic Technology, Water & Sanitation, Welding & Fabrication, Analytical Chemistry, "
            "Applied Biology, Applied Chemistry, Environmental Science, Nutrition & Dietetics, "
            "Catering & Accommodation, Fashion Design, Food & Beverage.\n"
            "Certificates (KCSE D or equivalent): Agriculture, Animal Health, Food Science, Agripreneurship, "
            "Horticulture, Business Administration, Business Management, Procurement, HR, Social Work, IT, "
            "Automotive, Electrical, Building & Construction.\n"
            "Diploma tuition: Ksh. 18,000 per term (1 year). Certificate tuition: Ksh. 18,000 per term."
        ),
    },
    {
        "keywords": ["diploma entry", "diploma requirements", "kcse c-"],
        "response": (
            "TVET Diploma entry: KCSE mean grade C- (minus) or equivalent, OR K.C.E Division II, "
            "OR one Principal Pass at K.A.C.E., OR Craft Certificate (Level 5) in a related field. "
            "Some programmes (e.g. Animal Health, Nutrition) have higher/specific subject requirements."
        ),
    },
    {
        "keywords": ["certificate entry", "certificate requirements", "kcse d"],
        "response": (
            "TVET Certificate entry: KCSE mean grade D (plain) or equivalent, OR at least Division III in K.C.E, "
            "OR completion of an Artisan Certificate (Level 4) in a related area."
        ),
    },
    {
        "keywords": ["apply", "admission", "application", "join", "joining", "requirements"],
        "response": (
            "How to apply to MUST:\n"
            "Obtain application forms from MUST Main Campus (Nchiru) or Meru Town Campus (Hart Towers), "
            "or download from www.must.ac.ke.\n"
            "Application fee: Ksh. 2,500 (Ph.D.), Ksh. 1,500 (Masters), Ksh. 1,000 (Undergraduate), "
            "Ksh. 500 (Diploma/Certificate).\n"
            "Pay by Bankers Cheque or deposit into University accounts (Equity, Co-operative, KCB, NBK).\n"
            "Send forms to: THE REGISTRAR – ACADEMIC AND STUDENT AFFAIRS, MUST, P.O. Box 972-60200, Meru.\n"
            "Or apply online: admission.must.ac.ke"
        ),
    },
    {
        "keywords": ["fee", "fees", "tuition", "payment", "cost"],
        "response": (
            "MUST tuition fees (per semester unless stated):\n"
            "Ph.D.: Ksh. 105,000  |  Masters: Ksh. 60,000  |  Undergraduate: Ksh. 45,000  |  Nursing: Ksh. 50,000\n"
            "TVET Diploma/Certificate: Ksh. 18,000 per term  |  Short courses: Ksh. 7,000–25,000\n"
            "Application fees: Ph.D. Ksh. 2,500, Masters Ksh. 1,500, Undergraduate Ksh. 1,000, Diploma/Cert Ksh. 500.\n"
            "Fees exclude statutory charges. Ask about a specific course for exact amounts."
        ),
    },
    {
        "keywords": ["announcement", "news", "updates", "notice", "latest"],
        "response": (
            "Latest MUST updates include: partnership with Customized Aviation Solutions Limited on drone technology, "
            "Safaricom CEO visit for CISED project, Nation Media Group skills partnership, National Research Fund "
            "DigiHerb Kenya monitoring, ELISA technology installation, and CUE self-assessment training. "
            "Ask me about 'announcements' for the full list once the database is available."
        ),
    },
    {
        "keywords": ["careers", "procurement", "staff", "alumni", "donate"],
        "response": (
            "Visit the MUST website (www.must.ac.ke) and go to Join Us:\n"
            "- Students: apply for programmes\n- Staff: employment opportunities\n"
            "- Procurement: tender and supply opportunities\n- Careers: job vacancies\n"
            "- Alumni: join the alumni network\n- Donate: support the university\n\n"
            "Contact: +254 712524293  |  info@must.ac.ke"
        ),
    },
    {
        "keywords": ["about", "vision", "mission", "history", "established", "iso"],
        "response": (
            "Meru University of Science & Technology (MUST) - A World Class University of Excellence in Science and Technology.\n"
            "Established as a fully-fledged University following the Award of Charter on March 1, 2013.\n"
            "First university in Kenya awarded ISO 9001:2015 Certification; also ISO/IEC 27001:2013 certified.\n"
            "Vision: A World Class University of Excellence in Science and Technology.\n"
            "Mission: To provide Quality University Education, Training and Research in Science, Technology and Innovation.\n"
            "Core Values: Competitiveness, Innovation, Integrity, Professionalism, Quality."
        ),
    },
]

PROGRAMME_ALIASES = {
    "computer science": ["computer science", "computing", "cs", "omputer", "puter science"],
    "information technology": ["information technology", "it", "informtion technology"],
    "data science": ["data science", "datascience"],
    "computer security": ["computer security", "security", "forensics", "cyber security"],
    "business information technology": ["business information technology", "bit"],
    "information science": ["information science", "is"],
    "computer technology": ["computer technology"],
    "communication": ["communication", "journalism"],
    "masters": ["masters", "msc", "master"],
    "phd": ["phd", "doctor", "doctorate"],
    "diploma": ["diploma", "tvet"],
    "certificate": ["certificate"],
    "short course": ["short course", "icdl", "huawei", "cisco", "cctv"],
    "agriculture": ["agriculture", "agri", "horticulture", "food science", "animal health", "agribusiness", "crop protection"],
    "business": ["business", "commerce", "economics", "bcom", "finance", "human resource", "hrm", "procurement", "supply chain", "accounting", "mba"],
    "engineering": ["engineering", "civil", "mechanical", "electrical", "btech", "technology"],
    "education": ["education", "teaching", "bed", "pgde", "med"],
    "nursing": ["nursing", "midwifery", "health", "nutrition", "dietetics"],
    "science": ["science", "mathematics", "physics", "chemistry", "biology", "statistics", "biotechnology", "biochemistry", "environmental", "public health", "clinical medicine", "medical laboratory"],
}


def _normalize(text):
    return "".join(ch for ch in text.lower() if ch.isalnum() or ch.isspace())


def _tokens(text):
    return [t for t in _normalize(text).split() if t]


def _match_score(question, keyword):
    """Return a score for how well keyword matches question, or None.
    Multi-word substring match scores higher than single-word token match.
    Score tuple: (has_multiword, keyword_length) — higher wins.
    """
    q = _normalize(question)
    kw = _normalize(keyword)
    q_tokens = set(_tokens(q))
    kw_tokens = set(_tokens(kw))

    # Multi-word keyword: substring match
    if len(kw_tokens) > 1:
        if kw in q:
            return (1, len(kw))
        return None

    # Single-word keyword: whole word token match, then substring match
    if kw in q_tokens:
        return (0, len(kw))
    if kw in q:
        return (0, len(kw))
    return None


def _suggest_programme(question):
    """If the question looks like a programme with a typo, suggest the right one."""
    q = _normalize(question)
    for name, aliases in PROGRAMME_ALIASES.items():
        for alias in aliases:
            if _match_score(q, alias) is not None:
                return name
    return None


def _hardcoded_reply(question):
    q = _normalize(question)

    # 1. Direct keyword match — pick the best scoring entry
    best_item = None
    best_score = None
    for item in KNOWLEDGE:
        for kw in item["keywords"]:
            score = _match_score(q, kw)
            if score is not None and (best_score is None or score > best_score):
                best_score = score
                best_item = item
                break  # one keyword match per entry is enough

    if best_item is not None:
        return best_item["response"] + CONTACT_INFO

    # 2. Programme suggestion for typos
    suggestion = _suggest_programme(q)
    if suggestion:
        return (
            f"Did you mean '{suggestion}'? Here is information about {suggestion} at MUST:\n\n"
            + _topic_reply(suggestion)
            + CONTACT_INFO
        )

    # 3. Generic always-reply
    return (
        "I'm here to help with information about Meru University of Science & Technology.\n\n"
        "You can ask me about: programmes, courses, admissions, fees, intakes, campuses, "
        "short courses, TVET diplomas/certificates, or university contacts.\n\n"
        "Examples: 'computer science', 'fees', 'intake', 'diploma', 'contact'."
        + CONTACT_INFO
    )


def _topic_reply(topic):
    q = _normalize(topic)
    best_item = None
    best_score = None
    for item in KNOWLEDGE:
        for kw in item["keywords"]:
            score = _match_score(q, kw)
            if score is not None and (best_score is None or score > best_score):
                best_score = score
                best_item = item
                break
    if best_item is not None:
        return best_item["response"]
    return "I don't have detailed information on that topic right now."


def _programme_short_name(programme_name):
    prefixes = (
        "Bachelor of Science in ",
        "Bachelor of Technology in ",
        "Bachelor of ",
        "Diploma in ",
    )
    for prefix in prefixes:
        if programme_name.startswith(prefix):
            return programme_name[len(prefix):]
    return programme_name


def _append_contact(response):
    if CONTACT_INFO.strip() not in response:
        return response + CONTACT_INFO
    return response


def get_response(user_message):
    connection = create_connection()

    if connection is not None:
        cursor = connection.cursor(dictionary=True)
        try:
            question = user_message.lower().strip()
            course_keywords = [
                "course", "courses", "program", "programs", "programme", "programmes",
                "degree", "degrees", "subject", "subjects", "unit", "units",
                "curriculum", "curricula",
            ]
            is_course_question = any(word in question for word in course_keywords)

            # 1. FAQs
            if not is_course_question:
                cursor.execute("SELECT question, answer, keywords FROM faqs")
                faqs = cursor.fetchall()
                for faq in faqs:
                    keywords = faq["keywords"] or ""
                    search_words = [w.strip() for w in keywords.lower().split(",") if w.strip()]
                    if any(word in question for word in search_words):
                        return _append_contact(faq["answer"])

            # 2. Courses
            if is_course_question:
                cursor.execute(
                    """
                    SELECT courses.course_name, courses.duration, programme_units.unit_name
                    FROM courses
                    LEFT JOIN programme_units ON programme_units.course_id = courses.course_id
                    ORDER BY courses.course_name, programme_units.unit_name
                    """
                )
                rows = cursor.fetchall()
                if rows:
                    programmes = {}
                    for row in rows:
                        programme = programmes.setdefault(
                            row["course_name"],
                            {"duration": row["duration"], "units": []},
                        )
                        if row["unit_name"]:
                            programme["units"].append(row["unit_name"])
                    matching = [n for n in programmes if n.lower() in question]
                    if not matching:
                        matching = [n for n in programmes if _programme_short_name(n).lower() in question]
                    selected = matching or list(programmes)
                    response = "Representative subject examples (not the official MUST curriculum):\n"
                    for name in selected:
                        p = programmes[name]
                        response += f"\n{name} ({p['duration']})\n"
                        if p["units"]:
                            response += "Courses offered may include:\n"
                            for unit in p["units"]:
                                response += f"- {unit}\n"
                        else:
                            response += "Course-unit information is not available yet.\n"
                    return _append_contact(response)

            # 3. Admissions
            admission_keywords = ["admission", "admissions", "application", "apply", "entry requirements", "requirements", "joining"]
            if any(word in question for word in admission_keywords):
                cursor.execute("SELECT programme, requirements, application_procedure FROM admissions")
                admissions = cursor.fetchall()
                if admissions:
                    response = "Here is the admission information:\n"
                    for a in admissions:
                        response += (
                            f"\nProgramme: {a['programme']}\n"
                            f"Requirements: {a['requirements']}\n"
                            f"Application procedure: {a['application_procedure']}\n"
                        )
                    return _append_contact(response)

            # 4. Announcements
            announcement_keywords = ["announcement", "announcements", "anouncement", "anouncements", "notice", "notices", "news", "updates", "university update", "latest update"]
            if any(word in question for word in announcement_keywords):
                cursor.execute("SELECT title, content, date_posted FROM announcements ORDER BY date_posted DESC")
                announcements = cursor.fetchall()
                if announcements:
                    response = "Latest university announcements:\n"
                    for item in announcements:
                        response += (
                            f"\nTitle: {item['title']}\n"
                            f"Details: {item['content']}\n"
                            f"Date: {item['date_posted']}\n"
                        )
                    return _append_contact(response)

            # 5. Fees
            fee_keywords = ["fee", "fees", "tuition", "payment", "cost", "charges"]
            if any(word in question for word in fee_keywords):
                cursor.execute("""
                    SELECT courses.course_name, fee_structures.academic_year,
                           fee_structures.semester, fee_structures.amount
                    FROM fee_structures
                    INNER JOIN courses ON fee_structures.course_id = courses.course_id
                    ORDER BY fee_structures.academic_year DESC
                """)
                fees = cursor.fetchall()
                if fees:
                    response = "Here is the available fee information:\n"
                    for f in fees:
                        response += (
                            f"\nCourse: {f['course_name']}\n"
                            f"Academic year: {f['academic_year']}\n"
                            f"Semester: {f['semester']}\n"
                            f"Amount: KSh {f['amount']}\n"
                        )
                    return _append_contact(response)

        except Exception as error:
            print("Chatbot error:", error)
        finally:
            cursor.close()
            connection.close()

    # DB unavailable or no match -> hardcoded knowledge (always replies)
    return _hardcoded_reply(user_message)


if __name__ == "__main__":
    print("\nWelcome to the University Chatbot!")
    print("Ask me about courses, admissions, fees, or announcements.")
    print("Type 'exit' to stop.\n")
    while True:
        message = input("You: ")
        if message.lower().strip() in ["exit", "quit", "bye"]:
            print("Bot: Goodbye! Have a nice day.")
            break
        print("Bot:", get_response(message))

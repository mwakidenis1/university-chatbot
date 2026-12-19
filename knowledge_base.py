"""Condensed factual catalogue from the MUST 2025-2026 prospectus."""

SOURCE_YEAR = "2025-2026"

QUERY_ALIASES = {
    "omputer sci": "computer science",
    "computer sci": "computer science",
    "comp sci": "computer science",
    "programmea": "programmes",
    "feez": "fees",
    "comp": "computer",
    "prog": "programmes",
    "fee": "fees",
    "bsc": "undergraduate",
    "msc": "masters",
    "bachelor": "undergraduate",
    "bachelors": "undergraduate",
    "dip": "diploma",
    "cert": "certificate",
    "mast": "masters",
    "master": "masters",
    "phd": "doctoral",
}

PROGRAMME_CATALOGUE = {
    "School of Agriculture and Food Science": {
        "undergraduate": [
            "BSc Agribusiness Management",
            "BSc Agriculture",
            "BSc Animal Health and Production",
            "BSc Crop Protection",
            "BSc Agricultural Education and Extension",
            "BSc Horticulture",
            "BSc Food Science and Technology",
            "BSc Food Science and Management",
            "BSc Food Science and Nutrition",
            "BSc Hospitality and Tourism Management",
        ],
        "masters": [
            "MSc Horticulture",
            "MSc Agriculture",
            "MSc Food Science and Technology",
        ],
        "doctoral": ["PhD Agricultural Science", "PhD Food Science"],
    },
    "School of Business and Economics": {
        "undergraduate": [
            "Bachelor of Commerce",
            "Bachelor of Procurement and Logistics Management",
            "Bachelor of Business Administration",
            "BSc Economics",
            "BSc Finance",
            "BSc Human Resource Management",
            "BSc Applied Accounting",
            "BSc Economics and Statistics",
            "BSc E-Commerce",
        ],
        "masters": ["Master of Business Administration", "MSc Entrepreneurship"],
        "doctoral": ["PhD Business Management"],
        "certificate": ["Certificate in Accounting and Management Skills"],
    },
    "School of Computing and Informatics": {
        "undergraduate": [
            "BSc Computer Science",
            "BSc Computer Technology",
            "BSc Data Science",
            "BSc Computer Security and Forensics",
            "BSc Information Technology",
            "BSc Information Science",
            "Bachelor of Business Information Technology",
        ],
        "masters": [
            "MSc Computer Science",
            "MSc Information Technology",
            "MSc Data Science",
            "MSc Information Security and Audit",
        ],
        "doctoral": [
            "PhD Information Technology",
            "PhD Information System",
            "PhD Information Security and Audit",
            "PhD Computer Science",
        ],
    },
    "School of Engineering and Architecture": {
        "undergraduate": [
            "Bachelor of Technology Electrical and Electronic Engineering",
            "Bachelor of Technology Mechanical Engineering",
            "Bachelor of Technology Civil Engineering",
            "BSc Sanitation and Waste Management",
        ],
        "masters": ["MSc Sanitation"],
        "doctoral": ["PhD Sanitation and Waste Management"],
    },
    "School of Education": {
        "undergraduate": [
            "Bachelor of Education Science",
            "Bachelor of Education Arts",
            "Bachelor of Education Technology Civil Engineering",
            "Bachelor of Education Technology Electrical and Electronics Engineering",
            "Bachelor of Education Technology Mechanical Engineering",
        ],
        "masters": [
            "Master of Education Planning and Economics",
            "Master of Education Management and Leadership",
        ],
        "doctoral": ["PhD Education"],
        "postgraduate diploma": ["Postgraduate Diploma in Education"],
    },
    "School of Health Sciences": {
        "undergraduate": [
            "BSc Public Health",
            "BSc Community Health and Development",
            "BSc Medical Laboratory Sciences",
            "BSc Health Records and Information Management",
            "BSc Clinical Medicine and Community Health",
            "BSc Medical Microbiology",
        ],
        "masters": [
            "MSc Medical Education",
            "MSc Epidemiology",
            "MSc Public Health",
            "MSc Medical Microbiology",
        ],
        "doctoral": [
            "PhD Epidemiology",
            "PhD Public Health",
            "PhD Molecular Medicine",
        ],
    },
    "School of Nursing": {
        "undergraduate": [
            "BSc Nursing",
            "BSc Midwifery",
            "BSc Health Systems Management",
            "BSc Nursing Upgrading Programme",
            "BSc Human Nutrition and Dietetics",
        ],
        "masters": ["MSc Nursing"],
    },
    "School of Pure and Applied Sciences": {
        "undergraduate": [
            "BSc Environmental Science and Resource Management",
            "BSc Statistics",
            "BSc Actuarial Science",
            "BSc Mathematics and Computer Science",
            "BSc Physical Science Chemistry or Physics",
            "BSc Biological Science",
            "BSc Biotechnology",
            "BSc Biochemistry",
            "BSc Chemistry",
            "BSc Physics",
            "BSc Mathematics and Physics",
            "BSc Mathematics",
        ],
        "masters": [
            "MSc Applied Statistics",
            "MSc Applied Mathematics",
            "MSc Molecular Biology",
            "MSc Entomology",
            "MSc Environmental Science and Resource Management",
            "MSc Chemistry",
            "MSc Physics",
            "MSc Cement",
            "MSc Pure Mathematics",
        ],
        "doctoral": [
            "PhD Entomology",
            "PhD Mathematics",
            "PhD Chemistry",
            "PhD Physics",
        ],
        "postgraduate diploma": [
            "Postgraduate Diploma in Applied Statistics",
            "Postgraduate Diploma in Applied Mathematics",
            "Postgraduate Diploma in Pure Mathematics",
        ],
    },
    "TVET": {
        "diploma": [
            "Diploma in Animal Health and Production",
            "Diploma in Agriculture",
            "Diploma in Horticultural Production",
            "Diploma in Agricultural Extension",
            "Diploma in Agripreneurship",
            "Diploma in Food Science and Technology",
            "Diploma in Business Management",
            "Diploma in Supply Chain Management",
            "Diploma in Project Management",
            "Diploma in Human Resource Management",
            "Diploma in Digital Marketing",
            "Diploma in Social Work and Community Development",
            "Diploma in Sales and Marketing",
            "Diploma in Mechanical Engineering Construction Plant Option",
            "Diploma in Mechanical Engineering Production Option",
            "Diploma in Mechatronic Technology",
            "Diploma in Automotive Engineering",
            "Diploma in Building Technician",
            "Diploma in Civil Engineering",
            "Diploma in Construction Management",
            "Diploma in Water and Sanitation Engineering",
            "Diploma in Electrical Engineering",
            "Diploma in Applied Biology",
            "Diploma in Analytical Chemistry",
            "Diploma in Environmental Science and Technology",
            "Diploma in Information Communication Technology",
            "Diploma in Information Science",
            "Diploma in Information Technology",
            "Diploma in Nutrition and Dietetics",
            "Diploma in Catering and Accommodation Management",
            "Diploma in Food and Beverage Production Sales and Service Management",
            "Diploma in Fashion Design and Clothing Technology",
        ],
        "certificate": [
            "Certificate in Animal Health and Production",
            "Certificate in Agriculture",
            "Certificate in Agripreneurship",
            "Certificate in Agriculture Extension",
            "Certificate in Horticultural Production",
            "Certificate in Food Technology",
            "Certificate in Food and Beverage Sales and Service Management",
            "Certificate in Business Management",
            "Certificate in Human Resource Management",
            "Certificate in Social Work and Community Development",
            "Certificate in Supply Chain Management",
            "Certificate in Information Technology",
            "Certificate in Automotive Engineering",
            "Certificate in Electrical Operation Power Option",
            "Certificate in Building and Construction",
        ],
    },
    "Professional and short courses": {
        "professional": [
            "WASH in Emergencies",
            "Leadership Development in City Wide Inclusive Sanitation",
            "Public Health and Sanitation",
            "Black Soldier Fly Technology",
            "Certified Human Resource Professional",
            "Certified Public Accountants",
            "Certified Investment and Financial Analyst",
            "Certified Procurement and Supply Professional",
            "Institutional Management and Leadership",
            "Pedagogy and Andragogy",
            "Fashion and Design",
            "International Certification of Digital Literacy",
            "Huawei HCIA-Datacom and HCNA-Security",
            "Cisco CCNA and CCNP",
            "Certificate in CCTV Installation",
            "Driving School",
        ],
    },
}

PROSPECTUS_FACTS = {
    "intakes": (
        "The 2025-2026 prospectus states that intakes are in January, May, "
        "and September."
    ),
    "campuses": (
        "The prospectus lists the Main Campus at Nchiru, Meru Town Campus "
        "(Hart Towers), and Marimba Learning Centre. The Main Campus is "
        "described as 15 km from Meru Town along the Meru-Maua highway."
    ),
    "fees": (
        "The prospectus lists representative tuition amounts of Ksh. 45,000 "
        "per semester for undergraduate programmes, Ksh. 60,000 per semester "
        "for master's programmes, Ksh. 105,000 per semester for doctoral "
        "programmes, Ksh. 25,000 per term for TVET diplomas, and Ksh. 18,000 "
        "per term for TVET certificates. Professional course fees vary. "
        "Statutory charges are excluded; confirm the current fee structure."
    ),
    "application": (
        "The prospectus gives application fees of Ksh. 2,500 for PhD, "
        "Ksh. 1,500 for master's, Ksh. 1,000 for undergraduate, and Ksh. 500 "
        "for diploma and certificate programmes. It lists www.must.ac.ke "
        "and admission.must.ac.ke for application information. Confirm "
        "current fees and application steps through official MUST channels."
    ),
}

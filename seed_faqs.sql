-- Seed FAQs so the chatbot always has keyword-based answers
-- Run against the university_chatbot database:
--   mysql -u root -p university_chatbot < seed_faqs.sql

CREATE TABLE IF NOT EXISTS faqs (
    faq_id INT NOT NULL AUTO_INCREMENT,
    question VARCHAR(255) NOT NULL,
    answer TEXT NOT NULL,
    keywords VARCHAR(255) NOT NULL DEFAULT '',
    PRIMARY KEY (faq_id)
);

INSERT IGNORE INTO faqs (question, answer, keywords) VALUES
('How do I contact Meru University of Science & Technology?',
 'You can reach Meru University of Science & Technology at:\nCall: +254 712524293\nEmail: info@must.ac.ke\nP.O. Box 972-60200, Meru, Kenya',
 'contact, call, email, phone, address, telephone, reach'),

('Where is MUST located?',
 'Meru University of Science & Technology is located in Meru, Kenya. P.O. Box 972-60200, Meru, Kenya.',
 'location, where, located, address, meru, campus'),

('What programmes does MUST offer?',
 'MUST offers undergraduate, masters, and Doctor of Philosophy programmes across schools including Computing and Informatics, Business and Economics, Engineering and Architecture, Pure and Applied Sciences, Agriculture and Food Science, Education, Nursing, Health Sciences, and TVET.',
 'programmes, programs, courses, degrees, offer, study'),

('What undergraduate courses are available?',
 'MUST offers undergraduate programmes including Bachelor of Science in Data Science, Bachelor of Science in Computer Science, Bachelor of Science in Nursing, Bachelor of Science in Midwifery, Bachelor of Health Systems Management, Bachelor of Science in Cement & Concrete Technology, Bachelor of Commerce, and many more across all schools.',
 'undergraduate, courses, bachelor, degree'),

('What postgraduate programmes are available?',
 'MUST offers Masters programmes and Doctor of Philosophy programmes across all schools, including Master of Science in Computer Science, Master of Science in Nursing, Master of Science in Cement & Concrete, and PhD programmes.',
 'postgraduate, masters, phd, doctor of philosophy'),

('What TVET programmes are available?',
 'MUST offers TVET diploma and certificate programmes in Agriculture, Business Management, Engineering & Technology, and other sciences, such as Diploma in Agriculture, Diploma in Business Administration, Diploma in Civil Engineering, Diploma in Information Technology, and more.',
 'tvet, diploma, certificate, vocational'),

('How do I apply for admission?',
 'Visit the MUST website and use the Apply portal. Admission requirements vary by programme; contact the Registrar Academics for details.',
 'apply, admission, application, entry requirements, joining'),

('How much are tuition fees?',
 'Tuition fees vary by course, academic year, and semester. Ask me about fees for a specific course, or contact Student Finance for details.',
 'fees, tuition, payment, cost, charges'),

('What are the latest university announcements?',
 'Ask me about announcements or news to hear the latest MUST updates, including research partnerships, drone technology projects, and campus developments.',
 'announcements, news, updates, latest, notices'),

('Who is the Vice Chancellor?',
 'The Vice Chancellor leads Meru University of Science & Technology. Contact the university at +254 712524293 or info@must.ac.ke for the current office holder.',
 'vice chancellor, administration, management board'),

('What is CISED?',
 'The Centre for Industrial Skills, Enterprise and Development (CISED) is a MUST project focused on skills development, innovation, and industry-ready talent.',
 'cised, skills, enterprise, development, innovation'),

('Does MUST partner with industry?',
 'Yes. MUST partners with organizations such as Customized Aviation Solutions Limited (CAS) on drone technology, Safaricom on the CISED project, Nation Media Group on skills development, and the National Research Fund on DigiHerb Kenya.',
 'partner, partnership, industry, safaricom, aviation, drone, cased'),

('What is the Mariene Research Institute?',
 'The Mariene Research Institute is a MUST research initiative; President Ruto has called for fast-tracking its development as part of Mariene Development, a university city at the equator.',
 'mariene, research institute, president ruto, university city'),

('What is DigiHerb Kenya?',
 'DigiHerb Kenya is a project monitored and evaluated by the National Research Fund hosted at MUST.',
 'digiherb, national research fund, herbs'),

('Where can I find academic calendars?',
 'Academic calendars are available under Student Information on the MUST website, or contact the Registrar Academics.',
 'academic calendar, schedule, semester, registrar'),

('What student services are available?',
 'MUST provides accommodation, graduation services, student associations, student finance, e-MUST, library, ICT, careers, and health and wellness support.',
 'student services, accommodation, library, ict, careers, finance'),

('What diploma courses does MUST TVET offer?',
 'MUST TVET offers diploma programmes including Diploma in Agripreneurship, Diploma in Agricultural Extension, Diploma in Agriculture, Diploma in Animal Health and Production, Diploma in Food Science and Technology, Diploma in Horticultural Production, Diploma in Horticulture, Diploma in Business Administration, Diploma in Business Management, Diploma in Human Resource Management, Diploma in Marketing, Diploma in Project Management, Diploma in Purchasing and Supplies Management, Diploma in Sales and Marketing, Diploma in Social Work, Diploma in Supply Chain Management, Diploma in Information Communication Technician, Diploma in Information Communication Technology, Diploma in Information Science, Diploma in Information Studies, Diploma in Information Technology, Diploma in Automotive Engineering, Diploma in Building Technician, Diploma in Civil Engineering, Diploma in Construction Management, Diploma in Electrical Engineering, Diploma in Mechanical Engineering, Diploma in Mechanical Production Technology, Diploma in Mechanical Production Technician, Diploma in Mechatronic Technology, Diploma in Mechatronics, Diploma in Water and Sanitation Engineering, Diploma in Water Technology, Diploma in Welding and Fabrication, Diploma in Analytical Chemistry, Diploma in Applied Biology, Diploma in Applied Chemistry, Diploma in Environmental Science and Technology, Diploma in Human Nutrition and Dietetics, Diploma in Nutrition and Dietetics, Diploma in Catering and Accommodation, Diploma in Catering and Accommodation Management, Diploma in Fashion Design and Clothing Technology, Diploma in Food and Beverage Management, and Diploma in Food and Beverage Sales Management.',
 'tvet, diploma, courses, tvet programmes'),

('What certificate programmes does MUST TVET offer?',
 'MUST TVET offers certificate programmes including Certificate in Agriculture, Certificate in Animal Health and Production, Certificate in Food Science and Technology, Certificate in Agripreneurship, Certificate in Agriculture Extension, Certificate in Horticultural Production, Certificate in Business Administration, Certificate in Business Management, Certificate in Procurement and Supply Chain Management, Certificate in Human Resource Management, Certificate in Social Work and Community Development, Certificate in Food and Beverage Sales and Service Management, Certificate in Information Technology, Certificate in Automotive Engineering, Certificate in Electrical Installations, and Certificate in Building and Construction.',
 'certificate, tvet, programmes'),

('What are the entry requirements for TVET diploma programmes?',
 'Most TVET diploma programmes require a K.C.S.E mean grade of C- (minus) or equivalent, or K.C.E Division II, or one Principal Pass at K.A.C.E., or a Craft Certificate (Level 5) in a related field. Some programmes such as Diploma in Animal Health and Production and Diploma in Human Nutrition and Dietetics have higher or subject-specific requirements. Duration is typically 1 year, full-time, at Main Campus (Nchiru), Meru Town Campus, or Marimba Learning Centre. Tuition fees are approximately Ksh. 18,000 per term.',
 'entry requirements, diploma, tvet, kcse, admission'),

('What are the entry requirements for TVET certificate programmes?',
 'Most TVET certificate programmes require a K.C.S.E mean grade of D (plain) or equivalent, or at least a Division III in the K.C.E examination, or completion of an Artisan Certificate (Level 4) in a related area.',
 'entry requirements, certificate, tvet, kcse'),

('How do I join MUST as a student?',
 'Visit the MUST website (must.ac.ke), go to Join Us > Students, and use the Apply portal. You can also contact the university at +254 712524293 or info@must.ac.ke.',
 'join, students, apply, application, join us'),

('How can I contact MUST for careers, procurement, or staff matters?',
 'Contact Meru University of Science & Technology at:\nCall: +254 712524293\nEmail: info@must.ac.ke\nP.O. Box 972-60200, Meru, Kenya\nFor careers, visit Join Us > Careers on the MUST website. For procurement, visit Join Us > Procurement.',
 'careers, procurement, staff, contact, join us'),

('When are MUST intakes?',
 'Meru University of Science and Technology (MUST) Main Campus, Meru Town Campus (Hart Towers) and Marimba Learning Centre intakes are in January, May and September of every year.',
 'intake, january, may, september, admission period'),

('Where are MUST campuses located?',
 'MUST campuses are Main Campus (Nchiru), Meru Town Campus (Hart Towers) and Marimba Learning Centre.',
 'campus, location, nchiru, hart towers, marimba'),

('What postgraduate programmes does the School of Computing and Informatics (SCI) offer?',
 'SCI offers Ph.D. in Computer Science, Masters in Computer Science, Masters of Science in Information Technology, and Masters of Science in Data Science. Duration: PhD 3 years, Masters 2 years. Mode of Study: Fulltime/Weekend. Campus: Meru Town Campus (Hart Towers). Tuition: PhD Ksh. 105,000 per semester; Masters Ksh. 60,000 per semester.',
 'postgraduate, phd, masters, computer science, information technology, data science, SCI'),

('What are the entry requirements for Ph.D. in Computer Science?',
 'Relevant Master\'s degree of MUST or an equivalent qualification from any other institution recognized by MUST Senate.',
 'phd, doctor of philosophy, computer science, entry requirements'),

('What are the entry requirements for Masters in Computer Science / MSc Information Technology / MSc Data Science?',
 'Bachelor\'s degree with at least Second Class Honours (Upper Division) in relevant courses (e.g. BSc Computer Science, BSc Information Technology, BSc Computer Technology, BSc Computer Security and Forensics, Bachelor of Business Information Technology, BSc Mathematics and Computer Science). OR Second Class Honours (Lower Division) with evidence of three years research experience OR five years relevant post-qualification work experience.',
 'masters, msc, entry requirements, second class honours, computer science, information technology, data science'),

('What undergraduate programmes does the School of Computing and Informatics (SCI) offer?',
 'SCI offers Bachelor of Science in Computer Science, Bachelor of Science in Computer Technology, Bachelor of Science in Information Science, Bachelor of Business Information Technology, Bachelor of Science in Information Technology, Bachelor of Science in Computer Security & Forensics, Bachelor of Science in Data Science, and Bachelor of Communication and Journalism.',
 'undergraduate, bachelor, BSc, SCI, computing, informatics'),

('What are the entry requirements for BSc Computer Science / BSc Computer Technology / BSc Computer Security & Forensics?',
 'Minimum mean grade of C+ (plus) in KCSE with at least a C (plain) in Mathematics, English and Physics/Physical Science OR Credit pass in Diploma in Computer Science or Information Technology or related field from KNEC or its equivalent.',
 'bsc computer science, bsc computer technology, bsc computer security, entry requirements, KCSE C+'),

('What are the entry requirements for BSc Information Science / BSc Business Information Technology / BSc Information Technology?',
 'K.C.S.E minimum grade of C+ (plus) and a minimum grade of C (plain) in Mathematics and English OR Distinction/Credit in Diploma in Computer Science or Information Technology or related field from KNEC or its equivalent.',
 'bsc information science, bsc business information technology, bsc information technology, entry requirements'),

('What are the entry requirements for BSc Data Science?',
 'Holder of K.C.S.E Mean Grade of C+ (plus) and above, with at least a C+ (plus) in Mathematics and C (plain) in any two of Chemistry, Physics/Physical Sciences, or Biology/Biological Sciences. OR holder of a relevant diploma with a Credit pass.',
 'bsc data science, entry requirements, KCSE C+ mathematics'),

('What are the entry requirements for Bachelor of Communication and Journalism?',
 'K.C.S.E (or equivalent) with minimum aggregate C+ (plus) and minimum C (plain) in English, OR K.A.C.E certificate with minimum two principal passes, two subsidiaries and a minimum credit pass in English at K.C.E, OR a Diploma in Communication or Journalism from an institution recognized by the University Senate. Those with Credit pass or Distinction may be admitted in the second year.',
 'communication, journalism, entry requirements, diploma'),

('What is the duration, mode of study, campus and tuition for undergraduate programmes?',
 'Duration: 8 semesters. Mode of Study: Full-time. Campus: Main Campus (Nchiru). Tuition fees per semester: Ksh. 45,000.',
 'duration, tuition, undergraduate, Ksh 45,000, Nchiru'),

('What professional and short courses does SCI offer?',
 'SCI offers International Certification of Digital Literacy (ICDL) Ksh. 16,000; Huawei Certifications HCIA-Datacom / HCIA-Security Ksh. 25,000; Cisco Certification CCNA / CCNP Ksh. 10,000 per module; Certificate in CCTV Installation Ksh. 20,000. Duration 40 hours (1 week for CCTV). Mode: Fulltime/Part time/weekend/Online. Campus: Main/Town.',
 'professional, short courses, ICDL, Huawei, Cisco, CCNA, CCNP, CCTV, fees'),

('What are the entry requirements for Certificate in CCTV Installation?',
 'KCSE D+ or equivalent.',
 'CCTV, certificate, entry requirements, KCSE D+');

CREATE TABLE IF NOT EXISTS programme_units (
    unit_id INT NOT NULL AUTO_INCREMENT,
    course_id INT NOT NULL,
    unit_name VARCHAR(150) NOT NULL,
    source_type VARCHAR(20) NOT NULL DEFAULT 'representative',
    PRIMARY KEY (unit_id),
    UNIQUE KEY uq_programme_unit (course_id, unit_name),
    CONSTRAINT fk_programme_units_course
        FOREIGN KEY (course_id) REFERENCES courses (course_id)
        ON DELETE CASCADE
);

INSERT IGNORE INTO programme_units (course_id, unit_name, source_type)
SELECT courses.course_id, units.unit_name, 'representative'
FROM courses
JOIN (
    SELECT 'Bachelor of Computer Science' AS programme_name, 'Programming Fundamentals' AS unit_name
    UNION ALL SELECT 'Bachelor of Computer Science', 'Data Structures and Algorithms'
    UNION ALL SELECT 'Bachelor of Computer Science', 'Computer Architecture'
    UNION ALL SELECT 'Bachelor of Computer Science', 'Database Systems'
    UNION ALL SELECT 'Bachelor of Computer Science', 'Operating Systems'
    UNION ALL SELECT 'Bachelor of Computer Science', 'Software Engineering'
    UNION ALL SELECT 'Bachelor of Computer Science', 'Computer Networks'
    UNION ALL SELECT 'Bachelor of Computer Science', 'Artificial Intelligence'

    UNION ALL SELECT 'Bachelor of Information Technology', 'Programming'
    UNION ALL SELECT 'Bachelor of Information Technology', 'Database Management'
    UNION ALL SELECT 'Bachelor of Information Technology', 'Computer Networking'
    UNION ALL SELECT 'Bachelor of Information Technology', 'Systems Analysis and Design'
    UNION ALL SELECT 'Bachelor of Information Technology', 'Web Development'
    UNION ALL SELECT 'Bachelor of Information Technology', 'Information Security'
    UNION ALL SELECT 'Bachelor of Information Technology', 'Cloud Computing'
    UNION ALL SELECT 'Bachelor of Information Technology', 'IT Project Management'

    UNION ALL SELECT 'Diploma in Computer Science', 'Introduction to Programming'
    UNION ALL SELECT 'Diploma in Computer Science', 'Web Design'
    UNION ALL SELECT 'Diploma in Computer Science', 'Database Fundamentals'
    UNION ALL SELECT 'Diploma in Computer Science', 'Computer Architecture'
    UNION ALL SELECT 'Diploma in Computer Science', 'Networking Fundamentals'
    UNION ALL SELECT 'Diploma in Computer Science', 'Software Development'
    UNION ALL SELECT 'Diploma in Computer Science', 'Operating Systems'
    UNION ALL SELECT 'Diploma in Computer Science', 'Computer Maintenance'

    UNION ALL SELECT 'Bachelor of Business Information Technology', 'Programming'
    UNION ALL SELECT 'Bachelor of Business Information Technology', 'Business Information Systems'
    UNION ALL SELECT 'Bachelor of Business Information Technology', 'Database Management'
    UNION ALL SELECT 'Bachelor of Business Information Technology', 'Systems Analysis'
    UNION ALL SELECT 'Bachelor of Business Information Technology', 'E-commerce'
    UNION ALL SELECT 'Bachelor of Business Information Technology', 'Business Analytics'
    UNION ALL SELECT 'Bachelor of Business Information Technology', 'Accounting'
    UNION ALL SELECT 'Bachelor of Business Information Technology', 'IT Project Management'

    UNION ALL SELECT 'Bachelor of Science in Computer Security and Forensics', 'Computer Security Fundamentals'
    UNION ALL SELECT 'Bachelor of Science in Computer Security and Forensics', 'Network Security'
    UNION ALL SELECT 'Bachelor of Science in Computer Security and Forensics', 'Cryptography'
    UNION ALL SELECT 'Bachelor of Science in Computer Security and Forensics', 'Digital Forensics'
    UNION ALL SELECT 'Bachelor of Science in Computer Security and Forensics', 'Security Risk Management'
    UNION ALL SELECT 'Bachelor of Science in Computer Security and Forensics', 'Incident Response'
    UNION ALL SELECT 'Bachelor of Science in Computer Security and Forensics', 'Secure Software Development'
    UNION ALL SELECT 'Bachelor of Science in Computer Security and Forensics', 'Cyber Law and Ethics'

    UNION ALL SELECT 'Bachelor of Science in Data Science', 'Introduction to Statistics'
    UNION ALL SELECT 'Bachelor of Science in Data Science', 'Python for Data Analysis'
    UNION ALL SELECT 'Bachelor of Science in Data Science', 'Data Management'
    UNION ALL SELECT 'Bachelor of Science in Data Science', 'Data Wrangling'
    UNION ALL SELECT 'Bachelor of Science in Data Science', 'Data Visualization'
    UNION ALL SELECT 'Bachelor of Science in Data Science', 'Machine Learning'
    UNION ALL SELECT 'Bachelor of Science in Data Science', 'Big Data Analytics'
    UNION ALL SELECT 'Bachelor of Science in Data Science', 'Data Ethics'

    UNION ALL SELECT 'Bachelor of Science in Agriculture', 'Introduction to Agriculture'
    UNION ALL SELECT 'Bachelor of Science in Agriculture', 'Crop Production'
    UNION ALL SELECT 'Bachelor of Science in Agriculture', 'Soil Science'
    UNION ALL SELECT 'Bachelor of Science in Agriculture', 'Animal Production'
    UNION ALL SELECT 'Bachelor of Science in Agriculture', 'Plant Pathology'
    UNION ALL SELECT 'Bachelor of Science in Agriculture', 'Agribusiness Management'
    UNION ALL SELECT 'Bachelor of Science in Agriculture', 'Agricultural Economics'
    UNION ALL SELECT 'Bachelor of Science in Agriculture', 'Irrigation and Water Management'

    UNION ALL SELECT 'Bachelor of Science in Horticulture', 'Principles of Horticulture'
    UNION ALL SELECT 'Bachelor of Science in Horticulture', 'Plant Anatomy and Physiology'
    UNION ALL SELECT 'Bachelor of Science in Horticulture', 'Horticultural Crop Production'
    UNION ALL SELECT 'Bachelor of Science in Horticulture', 'Soil Fertility'
    UNION ALL SELECT 'Bachelor of Science in Horticulture', 'Greenhouse Technology'
    UNION ALL SELECT 'Bachelor of Science in Horticulture', 'Plant Propagation'
    UNION ALL SELECT 'Bachelor of Science in Horticulture', 'Pest Management'
    UNION ALL SELECT 'Bachelor of Science in Horticulture', 'Postharvest Management'

    UNION ALL SELECT 'Bachelor of Commerce', 'Financial Accounting'
    UNION ALL SELECT 'Bachelor of Commerce', 'Microeconomics and Macroeconomics'
    UNION ALL SELECT 'Bachelor of Commerce', 'Business Law'
    UNION ALL SELECT 'Bachelor of Commerce', 'Marketing'
    UNION ALL SELECT 'Bachelor of Commerce', 'Business Finance'
    UNION ALL SELECT 'Bachelor of Commerce', 'Management Accounting'
    UNION ALL SELECT 'Bachelor of Commerce', 'Taxation'
    UNION ALL SELECT 'Bachelor of Commerce', 'Strategic Management'

    UNION ALL SELECT 'Bachelor of Technology in Civil Engineering', 'Engineering Mathematics'
    UNION ALL SELECT 'Bachelor of Technology in Civil Engineering', 'Engineering Drawing'
    UNION ALL SELECT 'Bachelor of Technology in Civil Engineering', 'Surveying'
    UNION ALL SELECT 'Bachelor of Technology in Civil Engineering', 'Construction Materials'
    UNION ALL SELECT 'Bachelor of Technology in Civil Engineering', 'Structural Analysis'
    UNION ALL SELECT 'Bachelor of Technology in Civil Engineering', 'Geotechnical Engineering'
    UNION ALL SELECT 'Bachelor of Technology in Civil Engineering', 'Hydraulics'
    UNION ALL SELECT 'Bachelor of Technology in Civil Engineering', 'Transport Engineering'

    UNION ALL SELECT 'Bachelor of Science in Nursing', 'Human Anatomy and Physiology'
    UNION ALL SELECT 'Bachelor of Science in Nursing', 'Fundamentals of Nursing'
    UNION ALL SELECT 'Bachelor of Science in Nursing', 'Medical-Surgical Nursing'
    UNION ALL SELECT 'Bachelor of Science in Nursing', 'Pharmacology'
    UNION ALL SELECT 'Bachelor of Science in Nursing', 'Community Health Nursing'
    UNION ALL SELECT 'Bachelor of Science in Nursing', 'Maternal and Child Health'
    UNION ALL SELECT 'Bachelor of Science in Nursing', 'Mental Health Nursing'
    UNION ALL SELECT 'Bachelor of Science in Nursing', 'Nursing Research and Ethics'

    UNION ALL SELECT 'Bachelor of Science in Public Health', 'Introduction to Public Health'
    UNION ALL SELECT 'Bachelor of Science in Public Health', 'Epidemiology'
    UNION ALL SELECT 'Bachelor of Science in Public Health', 'Biostatistics'
    UNION ALL SELECT 'Bachelor of Science in Public Health', 'Environmental Health'
    UNION ALL SELECT 'Bachelor of Science in Public Health', 'Health Promotion'
    UNION ALL SELECT 'Bachelor of Science in Public Health', 'Public Health Policy'
    UNION ALL SELECT 'Bachelor of Science in Public Health', 'Community Health'
    UNION ALL SELECT 'Bachelor of Science in Public Health', 'Health Systems Management'

    UNION ALL SELECT 'Bachelor of Science in Mathematics', 'Calculus'
    UNION ALL SELECT 'Bachelor of Science in Mathematics', 'Linear Algebra'
    UNION ALL SELECT 'Bachelor of Science in Mathematics', 'Discrete Mathematics'
    UNION ALL SELECT 'Bachelor of Science in Mathematics', 'Differential Equations'
    UNION ALL SELECT 'Bachelor of Science in Mathematics', 'Probability and Statistics'
    UNION ALL SELECT 'Bachelor of Science in Mathematics', 'Real Analysis'
    UNION ALL SELECT 'Bachelor of Science in Mathematics', 'Numerical Analysis'
    UNION ALL SELECT 'Bachelor of Science in Mathematics', 'Mathematical Modelling'
) AS units
ON units.programme_name = courses.course_name;

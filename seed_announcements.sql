-- Seed announcements from MUST website content
-- Run against the university_chatbot database:
--   mysql -u root -p university_chatbot < seed_announcements.sql

CREATE TABLE IF NOT EXISTS announcements (
    announcement_id INT NOT NULL AUTO_INCREMENT,
    title VARCHAR(255) NOT NULL,
    content TEXT NOT NULL,
    date_posted DATE NOT NULL,
    PRIMARY KEY (announcement_id)
);

INSERT IGNORE INTO announcements (title, content, date_posted) VALUES
('MUST hosts National Research Fund for monitoring and evaluation of DigiHerb Kenya',
 'MUST hosts the National Research Fund for monitoring and evaluation of DigiHerb Kenya.', '2026-11-26'),
('The Future is Taking Flight: MUST Partners with Customized Aviation Solutions Limited (CAS) To Advance Drone Technology',
 'MUST partners with Customized Aviation Solutions Limited (CAS) to advance drone technology.', '2026-11-23'),
('INTERNAL ADVERTISEMENT – TEMPORARY STAFF NOVEMBER 2026',
 'Internal advertisement for temporary staff positions, November 2026.', '2026-11-18'),
('MUST Strengthens Health Research and Laboratory Capabilities Through Installation of Advanced ELISA Technology',
 'MUST strengthens health research and laboratory capabilities through installation of advanced ELISA technology.', '2026-12-11'),
('MUST Strengthens Academic Excellence Through CUE-Facilitated Programme on Self-Assessment Training',
 'MUST strengthens academic excellence through a CUE-facilitated programme on self-assessment training.', '2026-12-11'),
('PRESIDENT RUTO CALLS FOR FAST-TRACKING OF MUST\'S MARIENE RESEARCH INSTITUTE',
 'President Ruto calls for fast-tracking of MUST\'s Mariene Research Institute.', '2026-12-08'),
('EXTERNAL ADVERTISMENT – NOVEMBER 2026',
 'External advertisement for positions, November 2026.', '2026-12-08'),
('MUST and Nation Media Group Partner to Advance Skills Development, Innovation and Industry-Ready Talent',
 'MUST and Nation Media Group partner to advance skills development, innovation and industry-ready talent.', '2026-12-08'),
('A University City at the Equator: Mariene Development Moves a Step Closer to Reality',
 'A university city at the equator: Mariene development moves a step closer to reality.', '2026-12-05'),
('TVET September–December 2026 End of Semester Examination Timetables – All Campuses',
 'TVET September–December 2026 end of semester examination timetables for all campuses.', '2026-11-30'),
('MUST and Customized Aviation Solutions Limited Strengthen Partnership in Drone Technology and Innovation',
 'MUST and Customized Aviation Solutions Limited strengthen partnership in drone technology and innovation.', '2026-11-20'),
('Resource Mobilization – Consultancies and Trainings Women on Leadership & Boards Executive Workshop 26th – 30th October 2026 | Ciala Resort, Kisumu',
 'Women on Leadership & Boards Executive Workshop, 26th–30th October 2026, Ciala Resort, Kisumu.', '2026-11-03'),
('Safaricom CEO Visits MUST to Assess Progress of CISED Project',
 'Safaricom CEO visits MUST to assess progress of CISED project.', '2026-10-23'),
('Centre for Industrial Skills, Enterprise and Development (CISED) Project Undergoes Dry-Run Inspection at Research, Innovation, Commercialization and Extension (RICE) – MUST',
 'CISED project undergoes dry-run inspection at RICE, MUST.', '2026-10-22'),
('MUST Explores Partnership with Customized Aviation Solutions Limited to Advance Drone Technology and Innovation',
 'MUST explores partnership with Customized Aviation Solutions Limited to advance drone technology and innovation.', '2026-09-22');

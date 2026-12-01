CREATE DATABASE IF NOT EXISTS `abhidyu21208765`;
USE `abhidyu21208765`;

SET FOREIGN_KEY_CHECKS = 0;

-- Table 1: candidate
DROP TABLE IF EXISTS `candidate`;
CREATE TABLE `candidate` (
  `candidate_id`     int          NOT NULL AUTO_INCREMENT,
  `first_name`       varchar(45)  NOT NULL,
  `surname`          varchar(45)  NOT NULL,
  `email`            varchar(100) DEFAULT NULL,
  `address`          varchar(100) DEFAULT NULL,
  `telephone_number` varchar(30)  DEFAULT NULL,
  PRIMARY KEY (`candidate_id`),
  UNIQUE KEY `uq_candidate_email` (`email`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- Table 2: skill
DROP TABLE IF EXISTS `skill`;
CREATE TABLE `skill` (
  `skill_id`   int         NOT NULL AUTO_INCREMENT,
  `skill_name` varchar(50) NOT NULL,
  PRIMARY KEY (`skill_id`),
  UNIQUE KEY `uq_skill_name` (`skill_name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

LOCK TABLES `skill` WRITE;
INSERT INTO `skill` (`skill_id`, `skill_name`) VALUES
(1,  'SQL'),
(2,  'Python'),
(3,  'Java'),
(4,  'Data Analysis'),
(5,  'Cloud Computing'),
(6,  'Project Management'),
(7,  'Financial Analysis'),
(8,  'Cybersecurity'),
(9,  'Machine Learning'),
(10, 'Communication Skills'),
(11, 'Customer Service'),
(12, 'Network Engineering'),
(13, 'Regulatory Compliance'),
(14, 'Quality Assurance'),
(15, 'DevOps'),
(16, 'Business Analysis'),
(17, 'Accounting'),
(18, 'Risk Management'),
(19, 'Civil Engineering'),
(20, 'Product Management');
UNLOCK TABLES;

-- Table 3: candidate_skill
DROP TABLE IF EXISTS `candidate_skill`;
CREATE TABLE `candidate_skill` (
  `candidate_id` int NOT NULL,
  `skill_id`     int NOT NULL,
  PRIMARY KEY (`candidate_id`, `skill_id`),
  KEY `skill_id_idx` (`skill_id`),
  CONSTRAINT `fk_cs_candidate` FOREIGN KEY (`candidate_id`) REFERENCES `candidate` (`candidate_id`) ON DELETE CASCADE,
  CONSTRAINT `fk_cs_skill`     FOREIGN KEY (`skill_id`)     REFERENCES `skill` (`skill_id`)     ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- Table 4: company
DROP TABLE IF EXISTS `company`;
CREATE TABLE `company` (
  `company_id`     int          NOT NULL AUTO_INCREMENT,
  `company_name`   varchar(100) NOT NULL,
  `sector`         varchar(60)  NOT NULL,
  `location`       varchar(100) DEFAULT NULL,
  `city`           varchar(50)  DEFAULT 'Dublin',
  `founded_year`   int          DEFAULT NULL,
  `employee_count` int          DEFAULT NULL,
  PRIMARY KEY (`company_id`),
  UNIQUE KEY `uq_company_name` (`company_name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

LOCK TABLES `company` WRITE;
INSERT INTO `company` (`company_id`, `company_name`, `sector`, `location`, `city`, `founded_year`, `employee_count`) VALUES
-- Technology
(1,  'Google Ireland',             'Technology',                 'Grand Canal Dock, Dublin 2',           'Dublin', 2003, 8000),
(2,  'Meta Platforms Ireland',     'Technology',                 'Ballsbridge, Dublin 4',                'Dublin', 2008, 5000),
(3,  'Microsoft Ireland',          'Technology',                 'Leopardstown, Dublin 18',              'Dublin', 1988, 2500),
(4,  'LinkedIn Ireland',           'Technology',                 'Wilton Plaza, Dublin 2',               'Dublin', 2010, 1800),
(5,  'Amazon Ireland',             'Technology',                 'Burlington Road, Dublin 4',            'Dublin', 2004, 3500),
(6,  'Apple Ireland',              'Technology',                 'Hollyhill, Cork / Dublin',             'Dublin', 1980, 6000),
(7,  'Oracle Ireland',             'Technology',                 'East Point Business Park, Dublin 3',   'Dublin', 1990, 4000),
(8,  'SAP Ireland',                'Technology',                 'Fitzwilliam Hall, Dublin 2',           'Dublin', 1997, 2000),
(9,  'Workday Ireland',            'Technology',                 'North Dock, Dublin 1',                 'Dublin', 2012, 1500),
(10, 'Stripe Ireland',             'Technology',                 'Grand Canal Street, Dublin 2',         'Dublin', 2010, 2000),
(11, 'Coinbase Ireland',           'Technology',                 'Spencer Dock, Dublin 1',               'Dublin', 2021,  500),
(12, 'HubSpot Ireland',            'Technology',                 'Docklands, Dublin 1',                  'Dublin', 2013, 1200),
(13, 'Adobe Ireland',              'Technology',                 'Sandyford, Dublin 18',                 'Dublin', 2005,  900),
(14, 'ServiceNow Ireland',         'Technology',                 'Burlington Road, Dublin 4',            'Dublin', 2016,  700),
(15, 'Twilio Ireland',             'Technology',                 'Grand Canal Dock, Dublin 2',           'Dublin', 2018,  400),
(16, 'Intercom Ireland',           'Technology',                 'Stephen Court, Dublin 2',              'Dublin', 2011,  600),
-- Finance & Banking
(17, 'AIB (Allied Irish Banks)',   'Finance & Banking',          'Bankcentre, Ballsbridge, Dublin 4',    'Dublin', 1966, 10000),
(18, 'Bank of Ireland',            'Finance & Banking',          'Baggot Street, Dublin 2',              'Dublin', 1783, 10500),
(19, 'Permanent TSB',              'Finance & Banking',          'St. Stephens Green, Dublin 2',         'Dublin', 1884,  3000),
(20, 'Ulster Bank Ireland',        'Finance & Banking',          'Georges Quay, Dublin 2',               'Dublin', 1836,  2800),
(21, 'Citibank Europe',            'Finance & Banking',          'North Wall Quay, Dublin 1',            'Dublin', 1965,  3200),
(22, 'Barclays Bank Ireland',      'Finance & Banking',          'One Molesworth Street, Dublin 2',      'Dublin', 2018,  1500),
(23, 'HSBC Ireland',               'Finance & Banking',          'Custom House Quay, Dublin 1',          'Dublin', 2000,  1200),
(24, 'JPMorgan Ireland',           'Finance & Banking',          'Kilmore House, Spencer Dock, Dublin 1', 'Dublin', 2000, 2000),
(25, 'State Street Ireland',       'Finance & Banking',          'Sir John Rogersons Quay, Dublin 2',    'Dublin', 1991,  2500),
(26, 'Northern Trust Ireland',     'Finance & Banking',          'Bank Street, IFSC, Dublin 1',          'Dublin', 1996,  1800),
(27, 'Mastercard Ireland',         'Finance & Banking',          'Leopardstown, Dublin 18',              'Dublin', 2009,  1000),
(28, 'PayPal Europe',              'Finance & Banking',          'North Wall Quay, Dublin 1',            'Dublin', 2003,  2800),
(29, 'J&E Davy Holdings',          'Finance & Banking',          'Dawson Street, Dublin 2',              'Dublin', 1926,   800),
(30, 'BNY Mellon Ireland',         'Finance & Banking',          'Harbourmaster Place, Dublin 1',        'Dublin', 2000,  1600),
-- Insurance & Asset Management
(31, 'Zurich Insurance Ireland',   'Insurance & Asset Mgmt',    'Zurich House, Ballsbridge, Dublin 4',  'Dublin', 1991,  1500),
(32, 'Aviva Ireland',              'Insurance & Asset Mgmt',    'One Park Place, Dublin 2',             'Dublin', 2000,  1200),
(33, 'Irish Life Group',           'Insurance & Asset Mgmt',    'Lower Abbey Street, Dublin 1',         'Dublin', 1939,  2000),
(34, 'FBD Insurance',              'Insurance & Asset Mgmt',    'FBD House, Bluebell, Dublin 12',       'Dublin', 1969,   900),
-- Consulting
(35, 'Accenture Ireland',          'Consulting',                 'Spencer Dock, Dublin 1',               'Dublin', 1989,  3000),
(36, 'Deloitte Ireland',           'Consulting',                 'Deloitte & Touche House, Dublin 2',    'Dublin', 1990,  2800),
(37, 'PwC Ireland',                'Consulting',                 'Spencer Dock, Dublin 1',               'Dublin', 1990,  3500),
(38, 'KPMG Ireland',               'Consulting',                 'Harbourmaster Place, Dublin 1',        'Dublin', 1990,  2500),
(39, 'EY Ireland',                 'Consulting',                 'Harcourt Centre, Dublin 2',            'Dublin', 1989,  2200),
(40, 'Grant Thornton Ireland',     'Consulting',                 'City Quay, Dublin 2',                  'Dublin', 1993,   900),
(41, 'BDO Ireland',                'Consulting',                 'Beaux Lane House, Dublin 2',           'Dublin', 1985,   600),
(42, 'McKinsey & Company Ireland', 'Consulting',                 'Fitzwilliam Square, Dublin 2',         'Dublin', 1990,   300),
(43, 'Capgemini Ireland',          'Consulting',                 'Heuston South Quarter, Dublin 8',      'Dublin', 2002,  1000),
(44, 'Version 1 Software',         'Consulting',                 'Burlington House, Dublin 4',           'Dublin', 1996,  1800),
-- Pharma & MedTech
(45, 'Abbott Ireland',             'Pharma & MedTech',           'Cherrywood, Dublin 18',                'Dublin', 1946,  4000),
(46, 'Pfizer Ireland',             'Pharma & MedTech',           'Pottery Road, Dublin 18',              'Dublin', 1969,  3500),
(47, 'MSD Ireland',                'Pharma & MedTech',           'Carlow / Dublin',                      'Dublin', 1976,  2500),
(48, 'Medtronic Ireland',          'Pharma & MedTech',           'Athlone / Dublin',                     'Dublin', 1999,  2000),
(49, 'Boston Scientific Ireland',  'Pharma & MedTech',           'Clonmel / Dublin',                     'Dublin', 1994,  4500),
(50, 'Stryker Ireland',            'Pharma & MedTech',           'Bray, Co. Wicklow',                    'Dublin', 1998,  2200),
(51, 'AstraZeneca Ireland',        'Pharma & MedTech',           'Lucan, Co. Dublin',                    'Dublin', 2000,   800),
(52, 'AbbVie Ireland',             'Pharma & MedTech',           'Citywest, Dublin 24',                  'Dublin', 2013,  1500),
(53, 'Novartis Ireland',           'Pharma & MedTech',           'Beech Hill Office Campus, Dublin 4',   'Dublin', 2000,   700),
(54, 'Takeda Ireland',             'Pharma & MedTech',           'Bray, Co. Wicklow',                    'Dublin', 2001,   600),
-- Engineering & Construction
(55, 'AECOM Ireland',              'Engineering & Construction',  'Sandyford, Dublin 18',                'Dublin', 1990,   800),
(56, 'Jacobs Engineering Ireland', 'Engineering & Construction',  'Bishops Square, Dublin 2',            'Dublin', 1996,   600),
(57, 'Ove Arup & Partners Ireland','Engineering & Construction',  'Iveagh Court, Dublin 2',              'Dublin', 1963,   700),
(58, 'Mott MacDonald Ireland',     'Engineering & Construction',  'City Gate, Dublin',                   'Dublin', 1995,   400),
(59, 'WSP Ireland',                'Engineering & Construction',  'Sandyford, Dublin 18',                'Dublin', 2000,   500),
(60, 'WS Atkins Ireland',          'Engineering & Construction',  'Sandyford, Dublin 18',                'Dublin', 1992,   450),
(61, 'John Sisk & Son',            'Engineering & Construction',  'Ballymun Road, Dublin 9',             'Dublin', 1859,  2000),
(62, 'Mercury Engineering',        'Engineering & Construction',  'East Wall Road, Dublin 3',            'Dublin', 1972,  1500),
(63, 'John Paul Construction',     'Engineering & Construction',  'Sandyford, Dublin 18',                'Dublin', 1951,   800),
(64, 'Roughan & O''Donovan',       'Engineering & Construction',  'Arena Road, Sandyford, Dublin 18',    'Dublin', 1976,   350),
(65, 'CRH Ireland',                'Engineering & Construction',  'Belgard Castle, Clondalkin, Dublin 22','Dublin',1970,  3000),
-- IT Services
(66, 'TCS Ireland',                'IT Services',                'Burlington Road, Dublin 4',            'Dublin', 2004,  1200),
(67, 'Cognizant Ireland',          'IT Services',                'Sandyford, Dublin 18',                 'Dublin', 2007,   900),
(68, 'Wipro Ireland',              'IT Services',                'City Edge, Dublin 22',                 'Dublin', 2008,   600),
-- Telecoms
(69, 'Vodafone Ireland',           'Telecoms',                   'Mountainview, Dublin 15',              'Dublin', 1996,  1500),
(70, 'Three Ireland',              'Telecoms',                   'Hutchison House, Dublin 2',            'Dublin', 2005,  1000),
-- Aviation & Transport
(71, 'Ryanair',                    'Aviation & Transport',       'Airside Business Park, Swords',        'Dublin', 1984,  4500),
(72, 'Aer Lingus',                 'Aviation & Transport',       'Dublin Airport, Co. Dublin',           'Dublin', 1936,  4000),
(73, 'DAA (Dublin Airport Authority)', 'Aviation & Transport',   'Dublin Airport, Co. Dublin',           'Dublin', 1937,  3500),
-- Retail & FMCG
(74, 'Dunnes Stores',              'Retail & FMCG',              'St. Stephens Green, Dublin 2',         'Dublin', 1944, 18000),
(75, 'Tesco Ireland',              'Retail & FMCG',              'Gresham House, Dublin 2',              'Dublin', 1997, 13000),
(76, 'Lidl Ireland',               'Retail & FMCG',              'Tallaght, Dublin 24',                  'Dublin', 2000,  6000),
(77, 'Musgrave Group',             'Retail & FMCG',              'Musgrave Market Place, Dublin',        'Dublin', 1876,  5000),
-- Legal
(78, 'A&L Goodbody',               'Legal',                      'IFSC, Dublin 1',                       'Dublin', 1835,   900),
(79, 'Eversheds Sutherland Ireland','Legal',                      'One Earlsfort Centre, Dublin 2',       'Dublin', 1988,   500),
(80, 'Goodbody Stockbrokers',      'Finance & Banking',          'Ballsbridge Park, Dublin 4',           'Dublin', 1877,   450);
UNLOCK TABLES;

-- Table 5: position
DROP TABLE IF EXISTS `position`;
CREATE TABLE `position` (
  `position_id`          int          NOT NULL AUTO_INCREMENT,
  `type_of_position`     varchar(80)  NOT NULL,
  `department`           varchar(60)  DEFAULT NULL,
  `advertising_position` varchar(10)  DEFAULT 'TRUE',
  `position_hiring`      int          NOT NULL,
  PRIMARY KEY (`position_id`),
  KEY `position_hiring_idx` (`position_hiring`),
  CONSTRAINT `fk_position_company` FOREIGN KEY (`position_hiring`) REFERENCES `company` (`company_id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- position rows inserted by build_pipeline.py

-- Table 6: position_skill
DROP TABLE IF EXISTS `position_skill`;
CREATE TABLE `position_skill` (
  `position_id` int NOT NULL,
  `skill_id`    int NOT NULL,
  PRIMARY KEY (`position_id`, `skill_id`),
  KEY `skill_id_idx` (`skill_id`),
  CONSTRAINT `fk_ps_position` FOREIGN KEY (`position_id`) REFERENCES `position` (`position_id`) ON DELETE CASCADE,
  CONSTRAINT `fk_ps_skill`    FOREIGN KEY (`skill_id`)    REFERENCES `skill` (`skill_id`)    ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- Table 7: application
DROP TABLE IF EXISTS `application`;
CREATE TABLE `application` (
  `application_id`   int  NOT NULL AUTO_INCREMENT,
  `candidate_id`     int  NOT NULL,
  `position_id`      int  NOT NULL,
  `application_date` date NOT NULL,
  -- stage_reached is the furthest stage, kept even after a rejection
  `stage_reached` enum('applied','shortlisted','interviewed','offered') NOT NULL DEFAULT 'applied',
  `outcome` enum('active','rejected') NOT NULL DEFAULT 'active',
  PRIMARY KEY (`application_id`),
  UNIQUE KEY `uq_candidate_position` (`candidate_id`, `position_id`),
  KEY `fk_app_position_idx`  (`position_id`),
  CONSTRAINT `fk_app_candidate` FOREIGN KEY (`candidate_id`) REFERENCES `candidate` (`candidate_id`) ON DELETE CASCADE,
  CONSTRAINT `fk_app_position`  FOREIGN KEY (`position_id`)  REFERENCES `position`  (`position_id`)  ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- application rows inserted by build_pipeline.py

-- Table 8: interview
DROP TABLE IF EXISTS `interview`;
CREATE TABLE `interview` (
  `interview_id`      int      NOT NULL AUTO_INCREMENT,
  `application_id`    int      NOT NULL,
  `interview_date`    datetime NOT NULL,
  PRIMARY KEY (`interview_id`),
  UNIQUE KEY `uq_interview_application` (`application_id`),
  CONSTRAINT `fk_interview_application` FOREIGN KEY (`application_id`) REFERENCES `application` (`application_id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- interview rows inserted by build_pipeline.py

-- Stored Procedures

-- 1. Overall Recruitment Funnel
DROP PROCEDURE IF EXISTS `GetOverallFunnel`;
DELIMITER ;;
CREATE PROCEDURE `GetOverallFunnel`()
BEGIN
    SELECT
        COUNT(DISTINCT a.application_id) AS total_applications,
        COUNT(DISTINCT CASE WHEN a.stage_reached <> 'applied' THEN a.application_id END) AS total_shortlisted,
        COUNT(DISTINCT i.interview_id)   AS total_interviews,
        COUNT(DISTINCT CASE WHEN a.stage_reached = 'offered' THEN a.application_id END) AS total_offers,
        ROUND(
            COUNT(DISTINCT CASE WHEN a.stage_reached <> 'applied' THEN a.application_id END) /
            GREATEST(COUNT(DISTINCT a.application_id), 1) * 100, 1
        ) AS shortlist_rate_pct,
        ROUND(
            COUNT(DISTINCT i.interview_id) /
            GREATEST(COUNT(DISTINCT a.application_id), 1) * 100, 1
        ) AS interview_rate_pct,
        ROUND(
            COUNT(DISTINCT CASE WHEN a.stage_reached = 'offered' THEN a.application_id END) /
            GREATEST(COUNT(DISTINCT i.interview_id), 1) * 100, 1
        ) AS offer_rate_pct,
        ROUND(
            COUNT(DISTINCT CASE WHEN a.stage_reached = 'offered' THEN a.application_id END) /
            GREATEST(COUNT(DISTINCT a.application_id), 1) * 100, 1
        ) AS overall_conversion_pct
    FROM application a
    LEFT JOIN interview i   ON a.application_id = i.application_id;
END ;;
DELIMITER ;

-- 2. Funnel Breakdown by Company
DROP PROCEDURE IF EXISTS `GetFunnelByCompany`;
DELIMITER ;;
CREATE PROCEDURE `GetFunnelByCompany`()
BEGIN
    SELECT
        c.company_id,
        c.company_name,
        c.sector,
        COUNT(DISTINCT a.application_id) AS applications,
        COUNT(DISTINCT i.interview_id)   AS interviews,
        COUNT(DISTINCT CASE WHEN a.stage_reached = 'offered' THEN a.application_id END) AS offers,
        ROUND(
            COUNT(DISTINCT i.interview_id) /
            GREATEST(COUNT(DISTINCT a.application_id), 1) * 100, 1
        ) AS app_to_interview_pct,
        ROUND(
            COUNT(DISTINCT CASE WHEN a.stage_reached = 'offered' THEN a.application_id END) /
            GREATEST(COUNT(DISTINCT i.interview_id), 1) * 100, 1
        ) AS interview_to_offer_pct,
        ROUND(
            COUNT(DISTINCT CASE WHEN a.stage_reached = 'offered' THEN a.application_id END) /
            GREATEST(COUNT(DISTINCT a.application_id), 1) * 100, 1
        ) AS overall_conversion_pct
    FROM company c
    LEFT JOIN position p    ON c.company_id  = p.position_hiring
    LEFT JOIN application a ON p.position_id = a.position_id
    LEFT JOIN interview i   ON a.application_id = i.application_id
    GROUP BY c.company_id, c.company_name, c.sector
    ORDER BY applications DESC, offers DESC;
END ;;
DELIMITER ;

-- 3. Funnel Breakdown by Sector
DROP PROCEDURE IF EXISTS `GetFunnelBySector`;
DELIMITER ;;
CREATE PROCEDURE `GetFunnelBySector`()
BEGIN
    SELECT
        c.sector,
        COUNT(DISTINCT c.company_id)     AS companies_in_sector,
        COUNT(DISTINCT a.application_id) AS applications,
        COUNT(DISTINCT i.interview_id)   AS interviews,
        COUNT(DISTINCT CASE WHEN a.stage_reached = 'offered' THEN a.application_id END) AS offers,
        ROUND(
            COUNT(DISTINCT i.interview_id) /
            GREATEST(COUNT(DISTINCT a.application_id), 1) * 100, 1
        ) AS interview_rate_pct,
        ROUND(
            COUNT(DISTINCT CASE WHEN a.stage_reached = 'offered' THEN a.application_id END) /
            GREATEST(COUNT(DISTINCT a.application_id), 1) * 100, 1
        ) AS conversion_rate_pct
    FROM company c
    LEFT JOIN position p    ON c.company_id  = p.position_hiring
    LEFT JOIN application a ON p.position_id = a.position_id
    LEFT JOIN interview i   ON a.application_id = i.application_id
    GROUP BY c.sector
    ORDER BY applications DESC;
END ;;
DELIMITER ;

-- 4. Company Conversion Rate Ranking
DROP PROCEDURE IF EXISTS `GetConversionRateComparison`;
DELIMITER ;;
CREATE PROCEDURE `GetConversionRateComparison`()
BEGIN
    SELECT
        c.company_name,
        c.sector,
        COUNT(DISTINCT a.application_id) AS applications,
        COUNT(DISTINCT i.interview_id)   AS interviews,
        COUNT(DISTINCT CASE WHEN a.stage_reached = 'offered' THEN a.application_id END) AS offers,
        ROUND(
            COUNT(DISTINCT CASE WHEN a.stage_reached = 'offered' THEN a.application_id END) /
            GREATEST(COUNT(DISTINCT a.application_id), 1) * 100, 1
        ) AS overall_conversion_pct
    FROM company c
    LEFT JOIN position p    ON c.company_id  = p.position_hiring
    LEFT JOIN application a ON p.position_id = a.position_id
    LEFT JOIN interview i   ON a.application_id = i.application_id
    GROUP BY c.company_id, c.company_name, c.sector
    ORDER BY overall_conversion_pct DESC, applications DESC;
END ;;
DELIMITER ;

-- 5. Funnel by Position / Job Role
DROP PROCEDURE IF EXISTS `GetFunnelByPositionType`;
DELIMITER ;;
CREATE PROCEDURE `GetFunnelByPositionType`()
BEGIN
    SELECT
        p.type_of_position,
        p.department,
        COUNT(DISTINCT a.application_id) AS applications,
        COUNT(DISTINCT i.interview_id)   AS interviews,
        COUNT(DISTINCT CASE WHEN a.stage_reached = 'offered' THEN a.application_id END) AS offers,
        ROUND(
            COUNT(DISTINCT i.interview_id) /
            GREATEST(COUNT(DISTINCT a.application_id), 1) * 100, 1
        ) AS interview_rate_pct,
        ROUND(
            COUNT(DISTINCT CASE WHEN a.stage_reached = 'offered' THEN a.application_id END) /
            GREATEST(COUNT(DISTINCT a.application_id), 1) * 100, 1
        ) AS conversion_rate_pct
    FROM position p
    LEFT JOIN application a ON p.position_id = a.position_id
    LEFT JOIN interview i   ON a.application_id = i.application_id
    GROUP BY p.type_of_position, p.department
    ORDER BY applications DESC;
END ;;
DELIMITER ;

-- 6. Skill Effectiveness in Pipeline
DROP PROCEDURE IF EXISTS `GetSkillEffectiveness`;
DELIMITER ;;
CREATE PROCEDURE `GetSkillEffectiveness`()
BEGIN
    SELECT
        s.skill_id,
        s.skill_name,
        COUNT(DISTINCT cs.candidate_id)  AS candidates_with_skill,
        COUNT(DISTINCT a.application_id) AS applications,
        COUNT(DISTINCT i.interview_id)   AS interviews,
        COUNT(DISTINCT CASE WHEN a.stage_reached = 'offered' THEN a.application_id END) AS offers,
        ROUND(
            COUNT(DISTINCT i.interview_id) /
            GREATEST(COUNT(DISTINCT a.application_id), 1) * 100, 1
        ) AS interview_success_pct,
        ROUND(
            COUNT(DISTINCT CASE WHEN a.stage_reached = 'offered' THEN a.application_id END) /
            GREATEST(COUNT(DISTINCT i.interview_id), 1) * 100, 1
        ) AS offer_success_pct
    FROM skill s
    LEFT JOIN candidate_skill cs ON s.skill_id      = cs.skill_id
    LEFT JOIN application a      ON cs.candidate_id  = a.candidate_id
    LEFT JOIN interview i   ON a.application_id = i.application_id
    GROUP BY s.skill_id, s.skill_name
    ORDER BY offers DESC, interviews DESC;
END ;;
DELIMITER ;

-- 7. Monthly Application Trend
DROP PROCEDURE IF EXISTS `GetMonthlyApplicationTrend`;
DELIMITER ;;
CREATE PROCEDURE `GetMonthlyApplicationTrend`()
BEGIN
    SELECT
        DATE_FORMAT(a.application_date, '%Y-%m') AS application_month,
        COUNT(DISTINCT a.application_id)         AS total_applications,
        COUNT(DISTINCT i.interview_id)            AS interviews_conducted,
        COUNT(DISTINCT CASE WHEN a.stage_reached = 'offered' THEN a.application_id END) AS offers_extended
    FROM application a
    LEFT JOIN interview i   ON a.application_id = i.application_id
    GROUP BY DATE_FORMAT(a.application_date, '%Y-%m')
    ORDER BY application_month ASC;
END ;;
DELIMITER ;

-- Views for Power BI

-- Per-company funnel summary
CREATE OR REPLACE VIEW `v_company_funnel_metrics` AS
SELECT
    c.company_id,
    c.company_name,
    c.sector,
    c.location,
    COUNT(DISTINCT a.application_id) AS applications,
    COUNT(DISTINCT i.interview_id)   AS interviews,
    COUNT(DISTINCT CASE WHEN a.stage_reached = 'offered' THEN a.application_id END) AS offers,
    ROUND(
        COUNT(DISTINCT i.interview_id) /
        GREATEST(COUNT(DISTINCT a.application_id), 1) * 100, 1
    ) AS interview_rate_pct,
    ROUND(
        COUNT(DISTINCT CASE WHEN a.stage_reached = 'offered' THEN a.application_id END) /
        GREATEST(COUNT(DISTINCT a.application_id), 1) * 100, 1
    ) AS conversion_rate_pct
FROM company c
LEFT JOIN position p    ON c.company_id  = p.position_hiring
LEFT JOIN application a ON p.position_id = a.position_id
LEFT JOIN interview i   ON a.application_id = i.application_id
GROUP BY c.company_id, c.company_name, c.sector, c.location;

-- Per-sector funnel summary
CREATE OR REPLACE VIEW `v_sector_funnel_metrics` AS
SELECT
    c.sector,
    COUNT(DISTINCT c.company_id)     AS companies,
    COUNT(DISTINCT a.application_id) AS applications,
    COUNT(DISTINCT i.interview_id)   AS interviews,
    COUNT(DISTINCT CASE WHEN a.stage_reached = 'offered' THEN a.application_id END) AS offers,
    ROUND(
        COUNT(DISTINCT i.interview_id) /
        GREATEST(COUNT(DISTINCT a.application_id), 1) * 100, 1
    ) AS interview_rate_pct,
    ROUND(
        COUNT(DISTINCT CASE WHEN a.stage_reached = 'offered' THEN a.application_id END) /
        GREATEST(COUNT(DISTINCT a.application_id), 1) * 100, 1
    ) AS conversion_rate_pct
FROM company c
LEFT JOIN position p    ON c.company_id  = p.position_hiring
LEFT JOIN application a ON p.position_id = a.position_id
LEFT JOIN interview i   ON a.application_id = i.application_id
GROUP BY c.sector;

-- Monthly application trend
CREATE OR REPLACE VIEW `v_monthly_application_trend` AS
SELECT
    DATE_FORMAT(a.application_date, '%Y-%m') AS month,
    COUNT(DISTINCT a.application_id)         AS applications,
    COUNT(DISTINCT i.interview_id)            AS interviews,
    COUNT(DISTINCT CASE WHEN a.stage_reached = 'offered' THEN a.application_id END) AS offers
FROM application a
LEFT JOIN interview i   ON a.application_id = i.application_id
GROUP BY DATE_FORMAT(a.application_date, '%Y-%m')
ORDER BY month ASC;

SET FOREIGN_KEY_CHECKS = 1;

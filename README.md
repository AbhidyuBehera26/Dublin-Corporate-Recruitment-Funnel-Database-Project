# Dublin Corporate Recruitment Funnel & Database Project (COMP2021)

**Student:** Abhidyu Behera (ID: 21208765)  
**Module:** COMP2021 – Database Systems  
**Location:** Dublin, Ireland  
**Tools Used:** MySQL 8.0 | Python 3.13 | Power BI Desktop & DAX | Matplotlib  

---

## Project Overview

This project is a relational database for tracking job applications in Dublin, with charts and a Power BI dashboard.

The data comes from two places:
* **Real Reference Data:** I made a table of **80 real companies** across 11 sectors (Tech, Finance, Pharma, Consulting, etc.). All 80 names appear in the Department of Enterprise, Tourism and Employment (DETE) list of employment permits issued to companies in 2024. The locations, founding years and employee counts are approximate.
* **Simulated Application Data:** Because real candidate applications are confidential, I wrote a Python script (`build_pipeline.py`) that generates **2,250 simulated applications** across 350 candidates and 207 job positions. The script compares candidate skills with the skills each job needs. The success rates at each stage are my own assumptions.

The main components of the project are:
1. **Relational Database Design (MySQL 8.0):** A normalised 3NF database (8 tables) with foreign key constraints, 7 stored procedures, and 3 SQL views.
2. **Data Generation (Python 3.13):** Python script that generates candidate profiles and matches candidate skills with job requirements.
3. **Charts (Matplotlib):** Script (`funnel_analysis.py`) that makes 6 charts of the hiring stages, company offer rates, sectors, skills and months.
4. **Dashboard (Power BI):** A two-page report (`PowerBI_Dashboard.pbix`) with DAX measures and slicers.

---

## Power BI Dashboard

The two-page dashboard reads its data from `clean_applications.csv`.

### Page 1: Overview
![Power BI Dashboard Overview](Executive_Overview.png)

### Page 2: Sectors and Monthly Trend
![Power BI Dashboard Analysis](Sector%20Deep%20Dive%20%26%20Hiring%20Trends.png)

### DAX Measures:
```dax
Total Applications = COUNTROWS('clean_applications')

Total Interviews = COUNT('clean_applications'[interview_date])

Total Offers = CALCULATE(COUNTROWS('clean_applications'), 'clean_applications'[offer_made] = 1)

Total Shortlisted = CALCULATE(COUNTROWS('clean_applications'), 'clean_applications'[stage_reached] IN {"shortlisted", "interviewed", "offered"})

Conversion Rate = DIVIDE([Total Offers], [Total Applications], 0)

Interview Rate = DIVIDE([Total Interviews], [Total Applications], 0)
```

---

## Simulation Results

> **Note:** The 80 companies are real. The 2,250 applications were simulated in Python to test the database and stored procedures.

| Stage | Count | Percentage | Notes |
|---|---|---|---|
| **Total Applications** | **2,250** | 100.0% | All applications across the 80 companies |
| **Shortlisted** | **638** | 28.4% | Passed the first CV screening (must have $\ge 1$ matching skill) |
| **Interviews Conducted** | **281** | 12.5% | Interviews as a share of applications |
| **Job Offers** | **102** | **4.5%** | Offers as a share of applications |

### Main Results:
1. **CV Screening:** This stage has the largest drop-off: **1,612 (71.6%)** are not shortlisted. Of these, 657 had no matching skill; the rest were screened out by the chance rules in the script.
2. **Interview to Offer:** 102 of 281 interviewed candidates receive an offer (**36.3%**).
3. **Skill Callback Rates:** **Financial Analysis** (18.6%), **Regulatory Compliance** (17.5%) and **SQL** (15.5%) have the highest interview rates; Network Engineering (6.1%) has the lowest. These differences come from the simulation rules and random sampling, not real market demand.
4. **Sectors:** Technology (15.2%), Finance & Banking (14.8%) and Consulting (14.3%) account for 44.3% of applications. Individual companies in sectors with few firms, such as Vodafone in Telecoms, receive more applications because of how the simulation picks sectors.

---

## Charts (Matplotlib)

The script `funnel_analysis.py` makes 6 charts from `clean_applications.csv` and `candidate_skills.csv`.

### 1. Overall Recruitment Funnel
Shows how many applications reach each of the four stages (Applied $\rightarrow$ Shortlisted $\rightarrow$ Interviewed $\rightarrow$ Offered).

![Overall Recruitment Pipeline](overall_pipeline.png)

---

### 2. Top 15 Dublin Employers by Hiring Volume
Compares applications, interviews and offers for the 15 companies with the most applications.

![Top Dublin Employers](funnel_by_company.png)

---

### 3. Company Conversion Rates vs. Dataset Average
Ranks companies with at least 15 applications by offer conversion rate against the dataset average of 4.5% (red dashed line). Rates are based on small counts.

![Conversion Rates by Company](conversion_rates.png)

---

### 4. Sector Comparison Funnel (2023 - 2024)
Shows applications, interviews and offers for all 11 sectors.

![Recruitment Distribution by Sector](sector_comparison.png)

---

### 5. Candidate Skill Effectiveness
Ranks interview callback rates for all 20 skills, calculated from the data. This matches `GetSkillEffectiveness()`.

![Skill Effectiveness](skill_effectiveness.png)

---

### 6. Monthly Recruitment Volume Trend (2023 - 2024)
Shows monthly totals. Dates are picked evenly, so there are no real seasonal patterns. January 2023 and October 2024 are partial months.

![Monthly Recruitment Trend](monthly_trend.png)

---

## Database Design

The relational database is designed in **Third Normal Form (3NF)** to avoid repeated data, with foreign keys linking the tables:

![ER diagram](er_diagram.png)

### Relational Tables:
1. `company`: 80 employers with sector, address, founded year, and employee count.
2. `candidate`: 350 job seekers with names, contact details, and Dublin addresses.
3. `skill`: 20 technical and commercial skills (Python, SQL, Cloud, DevOps, Regulatory Compliance, etc.).
4. `candidate_skill`: Links candidates to their skills (many-to-many).
5. `position`: 207 job openings tied to companies and departments.
6. `position_skill`: Links positions to the skills they need (many-to-many).
7. `application`: 2,250 application records with date, furthest stage reached (`applied`, `shortlisted`, `interviewed`, `offered`) and outcome (`active`, `rejected`).
8. `interview`: Interview timestamps, each linked to one application.

### Stored Procedures:
* `GetOverallFunnel()`: Counts total applications, shortlisted applications, interviews and offers, with percentages.
* `GetFunnelByCompany()`: Counts applications, interviews and offers for each company.
* `GetFunnelBySector()`: Counts the same totals for all 11 sectors.
* `GetConversionRateComparison()`: Ranks companies by conversion percentage.
* `GetFunnelByPositionType()`: Counts applications and offers by job role.
* `GetSkillEffectiveness()`: Shows interview and offer rates by skill.
* `GetMonthlyApplicationTrend()`: Counts applications, interviews and offers by month.

### SQL Views:
* `v_company_funnel_metrics`: Totals by company.
* `v_sector_funnel_metrics`: Totals by sector.
* `v_monthly_application_trend`: Totals by month.

---

## Repository Structure

```
COMP2021-main/
├── 21208765abhidyubehera.sql      # Database schema, 80 companies, procedures & views
├── clean_applications.sql         # SQL INSERT statements for 2,250 applications
├── clean_applications.csv         # Applications dataset (2,250 rows)
├── candidate_skills.csv           # Skills held by each candidate (used by the skill chart)
├── ie-companies.csv               # Table of 80 companies
├── ie-functions.csv               # Irish job function counts (reference only, not used by scripts)
├── build_pipeline.py              # Data generator and simulation script
├── funnel_analysis.py             # Python script generating 6 matplotlib charts
├── sensitivity_check.py           # Tests how much the results depend on the success rates
├── PowerBI_Dashboard.pbix         # Power BI report file
├── Executive_Overview.png               # Power BI Dashboard Page 1 screenshot
├── Sector Deep Dive & Hiring Trends.png # Power BI Dashboard Page 2 screenshot
├── er_diagram.png                # ER diagram of the database
├── overall_pipeline.png           # Funnel drop-off chart
├── funnel_by_company.png          # Top employers volume chart
├── conversion_rates.png           # Company offer rate chart
├── sector_comparison.png          # Sector comparison grouped bar chart
├── skill_effectiveness.png        # Skill callback rate ranking
├── monthly_trend.png              # 2023-2024 hiring trend line chart
├── requirements.txt               # Python package dependencies
├── .gitignore                     # Git ignore rules
└── README.md                      # Project documentation
```

---

## Setup & How to Run

### Prerequisites
* Python 3.10+
* MySQL Server 8.0+
* Power BI Desktop (optional, to view `.pbix`)

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Generate the Dataset (optional)
```bash
python build_pipeline.py
```
*The output files are already included. The script uses a fixed seed and recreates the same files each time.*

### 3. Set Up MySQL Database
*`mysql` must be on your PATH (usually `C:\Program Files\MySQL\MySQL Server 8.0\bin`). Run the schema file before the data file; it drops and recreates the tables.*

Run in PowerShell inside the project directory:
```powershell
# 1. Create database schema, tables, procedures, and views
Get-Content 21208765abhidyubehera.sql | mysql -u root -p

# 2. Insert candidates, positions, applications, and interviews
Get-Content clean_applications.sql | mysql -u root -p
```

### 4. Generate Charts
```bash
python funnel_analysis.py
```
*All 6 PNG charts will be saved to the folder.*

### 5. Test the Success Rates (optional)
```bash
python sensitivity_check.py
```
*Runs in a temporary folder, so the project data files are not changed.*

### 6. Open Power BI Dashboard
Open `PowerBI_Dashboard.pbix` in Power BI Desktop to view the dashboard and use the slicers.

---

## Use of AI

I used an AI tool (Claude, by Anthropic) to help me with this project. It was used to check the project for errors, correct and change parts of the Python and SQL code, regenerate the dataset and charts, write `sensitivity_check.py`, draw the ER diagram, guide me through the Power BI changes, find and check references, and write and edit parts of the report and this README. I made the Power BI changes and ran the MySQL and success rate checks myself.

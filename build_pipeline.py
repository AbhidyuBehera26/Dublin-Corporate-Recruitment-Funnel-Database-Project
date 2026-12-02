# build_pipeline.py
# Script to generate the recruitment dataset for 80 Dublin companies.
# Reads ie-companies.csv, creates candidates and positions, and generates
# applications based on candidate skills.

import os
import csv
import random
from datetime import datetime, timedelta

def main():
    # Set seed for reproducible results
    random.seed(42)

    base_dir = os.path.dirname(os.path.abspath(__file__))
    companies_csv = os.path.join(base_dir, "ie-companies.csv")
    output_csv = os.path.join(base_dir, "clean_applications.csv")
    output_sql = os.path.join(base_dir, "clean_applications.sql")
    output_skills_csv = os.path.join(base_dir, "candidate_skills.csv")

    if not os.path.exists(companies_csv):
        print(f"Error: {companies_csv} not found")
        return

    # 1. Load the 80 companies
    companies = []
    with open(companies_csv, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            companies.append({
                "company_id": int(row["company_id"]),
                "company_name": row["company_name"],
                "sector": row["sector"],
                "location": row["location"],
                "city": row["city"],
                "founded_year": int(row["founded_year"]),
                "employee_count": int(row["employee_count"])
            })

    print(f"Loaded {len(companies)} companies across {len(set(c['sector'] for c in companies))} sectors.")

    # 2. Skill dictionary (matching skill table in SQL)
    skill_names = {
        1: "SQL", 2: "Python", 3: "Java", 4: "Data Analysis",
        5: "Cloud Computing", 6: "Project Management", 7: "Financial Analysis",
        8: "Cybersecurity", 9: "Machine Learning", 10: "Communication Skills",
        11: "Customer Service", 12: "Network Engineering", 13: "Regulatory Compliance",
        14: "Quality Assurance", 15: "DevOps", 16: "Business Analysis",
        17: "Accounting", 18: "Risk Management", 19: "Civil Engineering",
        20: "Product Management"
    }

    # 3. Position templates defined by sector
    # Each template: (title, department, [skill_ids])
    sector_templates = {
        "Technology": [
            ("Senior Software Engineer", "Engineering", [1, 2, 3, 15]),
            ("Cloud Solutions Architect", "Engineering", [2, 5, 12, 15]),
            ("Data & AI Specialist", "Data Analytics", [1, 2, 4, 9]),
            ("Technical Product Manager", "Product Management", [4, 6, 10, 20]),
            ("Cybersecurity Analyst", "Information Security", [5, 8, 12, 18]),
            ("Solutions Support Specialist", "Customer Success", [5, 10, 11, 16])
        ],
        "Finance & Banking": [
            ("Financial Risk Analyst", "Risk & Analytics", [1, 4, 7, 18]),
            ("Corporate Banking Associate", "Corporate Banking", [6, 7, 10, 18]),
            ("Regulatory Compliance Officer", "Compliance", [1, 7, 13, 18]),
            ("Quantitative Developer", "Trading Technology", [1, 2, 7, 9]),
            ("Treasury & Fund Accountant", "Finance & Accounting", [1, 7, 16, 17])
        ],
        "Insurance & Asset Mgmt": [
            ("Actuarial Data Analyst", "Actuarial", [1, 2, 4, 7]),
            ("Claims & Risk Operations Lead", "Operations", [7, 10, 11, 18]),
            ("Asset Portfolio Analyst", "Asset Management", [1, 4, 7, 17]),
            ("Compliance Specialist", "Legal & Compliance", [10, 13, 16, 18])
        ],
        "Consulting": [
            ("Management Consultant", "Business Advisory", [4, 6, 10, 16]),
            ("Technology Consulting Associate", "Cloud & Digital", [1, 5, 6, 15]),
            ("Audit & Assurance Analyst", "Audit", [1, 7, 13, 17]),
            ("Data Strategy Consultant", "Analytics Advisory", [1, 2, 4, 16])
        ],
        "Pharma & MedTech": [
            ("Quality Assurance Associate", "Quality Operations", [6, 10, 13, 14]),
            ("Regulatory Affairs Specialist", "Regulatory Affairs", [10, 13, 14, 18]),
            ("Clinical Trial Data Analyst", "R&D", [1, 2, 4, 14]),
            ("Biomedical Systems Engineer", "Engineering Operations", [6, 14, 19])
        ],
        "Engineering & Construction": [
            ("Civil & Structural Engineer", "Engineering Design", [6, 10, 14, 19]),
            ("Project Controls Manager", "Project Delivery", [1, 4, 6, 16]),
            ("Site Operations Engineer", "Site Construction", [6, 10, 14, 19]),
            ("BIM & Digital Engineering Lead", "Technical Services", [2, 4, 6, 19])
        ],
        "IT Services": [
            ("Enterprise Software Developer", "Application Services", [1, 3, 5, 15]),
            ("Cloud DevOps Engineer", "Infrastructure Services", [2, 5, 12, 15]),
            ("IT Security Analyst", "Security Services", [5, 8, 12, 18])
        ],
        "Telecoms": [
            ("Network Infrastructure Engineer", "Network Engineering", [5, 8, 12, 15]),
            ("Telecom Operations Analyst", "Operations", [4, 10, 11, 16]),
            ("Product Solutions Specialist", "Product", [5, 6, 10, 20])
        ],
        "Aviation & Transport": [
            ("Flight Operations Analyst", "Flight Operations", [1, 4, 6, 16]),
            ("Aviation Safety Compliance Officer", "Safety & Compliance", [10, 13, 14, 18]),
            ("Airport Digital Systems Specialist", "IT Operations", [1, 5, 12, 15])
        ],
        "Retail & FMCG": [
            ("Supply Chain & Logistics Analyst", "Supply Chain", [1, 4, 6, 16]),
            ("Commercial Planning Associate", "Commercial Buying", [4, 7, 10, 16]),
            ("Operations Team Lead", "Retail Operations", [6, 10, 11, 16])
        ],
        "Legal": [
            ("Corporate Legal Associate", "Corporate Practice", [10, 13, 16, 18]),
            ("Financial Regulatory Analyst", "Compliance Advisory", [1, 7, 13, 18]),
            ("Litigation & Risk Associate", "Dispute Resolution", [10, 13, 14, 18])
        ]
    }

    # 4. Generate positions for each company (2 to 3 positions per company)
    positions = []
    position_skills = []
    pos_id_counter = 1001

    for comp in companies:
        sector = comp["sector"]
        templates = sector_templates[sector]  # unknown sector name stops the script
        
        # Larger companies open 3 roles, smaller open 2
        role_count = 3 if comp["employee_count"] >= 1500 else 2
        selected_templates = random.sample(templates, min(role_count, len(templates)))

        for title, dept, req_skills in selected_templates:
            pos_id = pos_id_counter
            pos_id_counter += 1

            positions.append({
                "position_id": pos_id,
                "type_of_position": title,
                "department": dept,
                "advertising_position": "TRUE",
                "position_hiring": comp["company_id"],
                "required_skill_ids": req_skills,
                "company_name": comp["company_name"],
                "sector": comp["sector"],
                "location": comp["location"]
            })

            for s_id in req_skills:
                position_skills.append({
                    "position_id": pos_id,
                    "skill_id": s_id
                })

    print(f"Generated {len(positions)} job positions across 80 companies.")

    # 5. Generate 350 realistic candidate profiles
    first_names = [
        "Liam", "Noah", "Jack", "Conor", "Sean", "Oisin", "Patrick", "Daniel",
        "Cian", "Finn", "Ciaran", "Cillian", "Darragh", "Fionn", "Eoin", "Ryan",
        "Luke", "James", "Dylan", "Adam", "Emma", "Sophie", "Emily", "Grace",
        "Fiadh", "Hannah", "Saoirse", "Aoife", "Ava", "Mia", "Ella", "Chloe",
        "Sarah", "Ciara", "Niamh", "Roisin", "Caoimhe", "Aisling", "Clodagh",
        "Sadhbh", "David", "Michael", "Brian", "Alex", "Ellen", "Laura", "Rachel",
        "Kate", "Rebecca", "Jessica", "Abhidyu", "Priya", "Rahul", "Aarav", "Ananya", "Rohan"
    ]

    surnames = [
        "Murphy", "Kelly", "O'Brien", "Ryan", "O'Sullivan", "O'Connor", "Walsh",
        "McCarthy", "Byrne", "O'Neill", "Lynch", "Doyle", "Brennan", "Dunne",
        "Burke", "Gallagher", "Clarke", "Hegarty", "Kennedy", "Flynn", "Collins",
        "Carey", "Barry", "Quinn", "Hayes", "Farrell", "Nolan", "Connolly",
        "Fitzgerald", "Kavanagh", "Behera", "Patel", "Sharma", "Singh", "Gupta", "Rao"
    ]

    dublin_areas = [
        "Grand Canal Dock, Dublin 2", "Ballsbridge, Dublin 4", "Rathmines, Dublin 6",
        "Ranelagh, Dublin 6", "Sandyford, Dublin 18", "Dundrum, Dublin 14",
        "Blackrock, Co. Dublin", "Dun Laoghaire, Co. Dublin", "Clontarf, Dublin 3",
        "Malahide, Co. Dublin", "Swords, Co. Dublin", "Castleknock, Dublin 15",
        "Lucan, Co. Dublin", "Tallaght, Dublin 24", "Belfield, Dublin 4",
        "Drumcondra, Dublin 9", "Smithfield, Dublin 7", "Docklands, Dublin 1",
        "Donnybrook, Dublin 4", "Leopardstown, Dublin 18"
    ]

    phone_prefixes = ["083", "085", "086", "087", "089"]

    # Candidate career tracks to ensure realistic clusters of skills
    skill_clusters = [
        [1, 2, 3, 5, 15],          # Software / Cloud / DevOps
        [1, 2, 4, 9, 16],          # Data Science / Analytics
        [1, 4, 7, 16, 17, 18],     # Finance / Accounting / Risk
        [4, 6, 10, 16, 20],        # Product / Business Consulting
        [6, 10, 13, 14, 18],       # Quality / Compliance / Safety
        [6, 10, 14, 19],           # Civil & Engineering
        [5, 8, 12, 15, 18],        # Cybersecurity & Networks
        [6, 10, 11, 16]            # Operations & Customer Support
    ]

    candidates = []
    candidate_skills = []

    for cand_id in range(101, 451):  # 350 candidates (IDs 101 to 450)
        fn = random.choice(first_names)
        sn = random.choice(surnames)
        clean_sn = sn.lower().replace("'", "").replace(" ", "")
        clean_fn = fn.lower()
        email = f"{clean_fn}.{clean_sn}{cand_id}@recruitment-ie.com"
        
        phone = f"{random.choice(phone_prefixes)}{random.randint(1000000, 9999999)}"
        address = random.choice(dublin_areas)

        candidates.append({
            "candidate_id": cand_id,
            "first_name": fn,
            "surname": sn,
            "email": email,
            "address": address,
            "telephone_number": phone
        })

        # Assign 3 to 5 coherent skills from a cluster plus 1 random general skill
        cluster = random.choice(skill_clusters)
        picked_skills = set(random.sample(cluster, min(random.randint(3, 4), len(cluster))))
        # Occasionally add a soft skill or complementary skill
        picked_skills.add(random.choice([10, 11, 6, 16]))

        for s_id in sorted(picked_skills):
            candidate_skills.append({
                "candidate_id": cand_id,
                "skill_id": s_id
            })

    # Build lookup for candidate skills
    candidate_skills_map = {}
    for cs in candidate_skills:
        cid = cs["candidate_id"]
        if cid not in candidate_skills_map:
            candidate_skills_map[cid] = set()
        candidate_skills_map[cid].add(cs["skill_id"])

    print(f"Generated {len(candidates)} candidates with skill profiles.")

    # 6. Generate 2,250 applications
    # Give slightly higher weight to larger sectors like tech and finance
    company_weights = []
    for pos in positions:
        sector = pos["sector"]
        if sector in ["Technology", "Finance & Banking", "Consulting"]:
            company_weights.append(3.0)
        elif sector in ["Pharma & MedTech", "Engineering & Construction"]:
            company_weights.append(2.0)
        else:
            company_weights.append(1.2)

    # Map candidate skills to relevant sectors
    # Most candidates apply to roles matching their background
    sector_by_skill = {
        1: ["Technology", "Finance & Banking", "Consulting", "IT Services"],
        2: ["Technology", "Finance & Banking", "IT Services"],
        3: ["Technology", "IT Services", "Finance & Banking"],
        4: ["Technology", "Finance & Banking", "Consulting", "Retail & FMCG"],
        5: ["Technology", "IT Services", "Telecoms", "Consulting"],
        6: ["Consulting", "Engineering & Construction", "Pharma & MedTech", "Aviation & Transport"],
        7: ["Finance & Banking", "Insurance & Asset Mgmt", "Consulting"],
        8: ["Technology", "IT Services", "Finance & Banking", "Telecoms"],
        9: ["Technology", "Finance & Banking", "Consulting"],
        10: ["Consulting", "Legal", "Retail & FMCG", "Telecoms"],
        11: ["Retail & FMCG", "Telecoms", "Technology", "Finance & Banking"],
        12: ["Technology", "IT Services", "Telecoms"],
        13: ["Legal", "Pharma & MedTech", "Finance & Banking", "Insurance & Asset Mgmt"],
        14: ["Pharma & MedTech", "Engineering & Construction", "Aviation & Transport"],
        15: ["Technology", "IT Services", "Telecoms"],
        16: ["Consulting", "Finance & Banking", "Retail & FMCG", "Technology"],
        17: ["Finance & Banking", "Insurance & Asset Mgmt", "Consulting"],
        18: ["Finance & Banking", "Insurance & Asset Mgmt", "Legal", "Pharma & MedTech"],
        19: ["Engineering & Construction", "Pharma & MedTech"],
        20: ["Technology", "Telecoms", "Retail & FMCG"]
    }

    # Group positions by sector for targeted application generation
    positions_by_sector = {}
    for pos in positions:
        sec = pos["sector"]
        if sec not in positions_by_sector:
            positions_by_sector[sec] = []
        positions_by_sector[sec].append(pos)

    total_target_apps = 2250
    applications = []
    interviews = []
    seen_apps = set()
    app_id = 1
    interview_id_counter = 5001

    start_date = datetime(2023, 1, 5)
    end_date = datetime(2024, 10, 15)
    days_range = (end_date - start_date).days

    while len(applications) < total_target_apps:
        cand = random.choice(candidates)
        cand_id = cand["candidate_id"]
        cand_skills = candidate_skills_map.get(cand_id, set())

        # Find sectors that match candidate skills
        preferred_sectors = set()
        for sid in cand_skills:
            if sid in sector_by_skill:
                preferred_sectors.update(sector_by_skill[sid])

        # 75% chance to apply in relevant sector, 25% across any sector
        if preferred_sectors and random.random() < 0.75:
            # sorted() matters: set order of strings changes between Python runs,
            # so without it random.seed(42) does not give the same dataset
            target_sector = random.choice(sorted(preferred_sectors))
            available_pos = positions_by_sector.get(target_sector, positions)
            pos = random.choice(available_pos)
        else:
            pos = random.choices(positions, weights=company_weights, k=1)[0]

        pos_id = pos["position_id"]

        pair = (cand_id, pos_id)
        if pair in seen_apps:
            continue
        seen_apps.add(pair)

        # Application date within the time range
        app_date = start_date + timedelta(days=random.randint(0, days_range))

        # Check how many required skills the candidate has
        req_skills = set(pos["required_skill_ids"])
        matching_count = len(cand_skills & req_skills)
        match_ratio = matching_count / max(len(req_skills), 1)

        # Stage 1: Screening / shortlisting
        # If the candidate has 0 matching skills, reject them
        if matching_count == 0:
            shortlist_prob = 0.00
        elif match_ratio < 0.35:
            shortlist_prob = 0.15
        elif match_ratio < 0.65:
            shortlist_prob = 0.55
        else:
            shortlist_prob = 0.88

        is_shortlisted = (random.random() < shortlist_prob)

        # Stage 2: Interview stage
        # Shortlisted candidates with better skill match have higher interview chances
        is_interviewed = False
        if is_shortlisted:
            if match_ratio >= 0.65:
                interview_prob = 0.65
            elif match_ratio >= 0.35:
                interview_prob = 0.40
            else:
                interview_prob = 0.15
            is_interviewed = (random.random() < interview_prob)

        # Stage 3: Offer stage
        # About 30-35% of candidates who interview get an offer
        is_offered = False
        if is_interviewed:
            if match_ratio >= 0.70:
                offer_prob = 0.42
            elif match_ratio >= 0.50:
                offer_prob = 0.30
            else:
                offer_prob = 0.15
            is_offered = (random.random() < offer_prob)

        # Furthest stage reached, kept even if the candidate is rejected later
        if is_offered:
            stage_reached = "offered"
        elif is_interviewed:
            stage_reached = "interviewed"
        elif is_shortlisted:
            stage_reached = "shortlisted"
        else:
            stage_reached = "applied"

        # Set final application status
        if is_offered:
            final_status = "offered"
        elif is_interviewed:
            final_status = "rejected" if random.random() < 0.65 else "interviewed"
        elif is_shortlisted:
            final_status = "rejected" if random.random() < 0.55 else "shortlisted"
        else:
            final_status = "rejected"

        outcome = "rejected" if final_status == "rejected" else "active"

        # Interview record
        int_date_str = ""
        offer_flag = "0"
        if is_interviewed:
            interview_date = app_date + timedelta(days=random.randint(10, 24), hours=random.randint(9, 16))
            # Move weekend interviews to the following Monday
            if interview_date.weekday() >= 5:
                interview_date += timedelta(days=7 - interview_date.weekday())
            int_date_str = interview_date.strftime("%Y-%m-%d %H:%M:%S")
            offer_flag = "1" if is_offered else "0"

            interviews.append({
                "interview_id": interview_id_counter,
                "application_id": app_id,
                "interview_date": int_date_str
            })
            interview_id_counter += 1

        applications.append({
            "application_id": app_id,
            "candidate_id": cand_id,
            "candidate_name": f"{cand['first_name']} {cand['surname']}",
            "position_id": pos_id,
            "position_title": pos["type_of_position"],
            "department": pos["department"],
            "company_id": pos["position_hiring"],
            "company_name": pos["company_name"],
            "sector": pos["sector"],
            "location": pos["location"],
            "application_date": app_date.strftime("%Y-%m-%d"),
            "status": final_status,
            "match_score": round(match_ratio * 100, 1),
            "interview_date": int_date_str,
            "offer_made": offer_flag,
            "stage_reached": stage_reached,
            "outcome": outcome
        })
        app_id += 1

    # 7. Write clean_applications.csv
    csv_headers = [
        "application_id", "candidate_id", "candidate_name", "position_id",
        "position_title", "department", "company_id", "company_name", "sector",
        "location", "application_date", "status", "match_score",
        "interview_date", "offer_made", "stage_reached", "outcome"
    ]

    with open(output_csv, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=csv_headers, lineterminator="\n")
        writer.writeheader()
        writer.writerows(applications)

    print(f"Exported {len(applications)} applications to {output_csv}")

    # Write candidate_skills.csv (used by the skill chart)
    with open(output_skills_csv, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["candidate_id", "skill_name"])
        for cs in candidate_skills:
            writer.writerow([cs["candidate_id"], skill_names[cs["skill_id"]]])

    # 8. Write clean_applications.sql
    with open(output_sql, mode="w", newline="\n", encoding="utf-8") as f:
        f.write("-- clean_applications.sql\n")
        f.write("-- Generated recruitment pipeline dataset for abhidyu21208765\n")
        f.write("USE `abhidyu21208765`;\n\n")
        f.write("SET FOREIGN_KEY_CHECKS = 0;\n\n")
        f.write("-- Clear previous data to allow safe re-runs\n")
        f.write("DELETE FROM `interview`;\n")
        f.write("DELETE FROM `application`;\n")
        f.write("DELETE FROM `position_skill`;\n")
        f.write("DELETE FROM `position`;\n")
        f.write("DELETE FROM `candidate_skill`;\n")
        f.write("DELETE FROM `candidate`;\n\n")

        # Candidates
        f.write("-- 1. Candidates\n")
        f.write("LOCK TABLES `candidate` WRITE;\n")
        f.write("INSERT INTO `candidate` (`candidate_id`, `first_name`, `surname`, `email`, `address`, `telephone_number`) VALUES\n")
        cand_lines = []
        for c in candidates:
            esc_fn = c["first_name"].replace("'", "''")
            esc_sn = c["surname"].replace("'", "''")
            esc_addr = c["address"].replace("'", "''")
            cand_lines.append(f"({c['candidate_id']}, '{esc_fn}', '{esc_sn}', '{c['email']}', '{esc_addr}', '{c['telephone_number']}')")
        f.write(",\n".join(cand_lines) + ";\n")
        f.write("UNLOCK TABLES;\n\n")

        # Candidate Skills
        f.write("-- 2. Candidate Skills\n")
        f.write("LOCK TABLES `candidate_skill` WRITE;\n")
        f.write("INSERT INTO `candidate_skill` (`candidate_id`, `skill_id`) VALUES\n")
        cs_lines = [f"({cs['candidate_id']}, {cs['skill_id']})" for cs in candidate_skills]
        f.write(",\n".join(cs_lines) + ";\n")
        f.write("UNLOCK TABLES;\n\n")

        # Positions
        f.write("-- 3. Positions\n")
        f.write("LOCK TABLES `position` WRITE;\n")
        f.write("INSERT INTO `position` (`position_id`, `type_of_position`, `department`, `advertising_position`, `position_hiring`) VALUES\n")
        pos_lines = []
        for p in positions:
            esc_title = p["type_of_position"].replace("'", "''")
            esc_dept = p["department"].replace("'", "''")
            pos_lines.append(f"({p['position_id']}, '{esc_title}', '{esc_dept}', '{p['advertising_position']}', {p['position_hiring']})")
        f.write(",\n".join(pos_lines) + ";\n")
        f.write("UNLOCK TABLES;\n\n")

        # Position Skills
        f.write("-- 4. Position Skills\n")
        f.write("LOCK TABLES `position_skill` WRITE;\n")
        f.write("INSERT INTO `position_skill` (`position_id`, `skill_id`) VALUES\n")
        ps_lines = [f"({ps['position_id']}, {ps['skill_id']})" for ps in position_skills]
        f.write(",\n".join(ps_lines) + ";\n")
        f.write("UNLOCK TABLES;\n\n")

        # Applications
        f.write("-- 5. Applications\n")
        f.write("LOCK TABLES `application` WRITE;\n")
        f.write("INSERT INTO `application` (`application_id`, `candidate_id`, `position_id`, `application_date`, `stage_reached`, `outcome`) VALUES\n")
        app_lines = []
        for a in applications:
            app_lines.append(f"({a['application_id']}, {a['candidate_id']}, {a['position_id']}, '{a['application_date']}', '{a['stage_reached']}', '{a['outcome']}')")
        f.write(",\n".join(app_lines) + ";\n")
        f.write("UNLOCK TABLES;\n\n")

        # Interviews
        f.write("-- 6. Interviews\n")
        f.write("LOCK TABLES `interview` WRITE;\n")
        f.write("INSERT INTO `interview` (`interview_id`, `application_id`, `interview_date`) VALUES\n")
        int_lines = []
        for i in interviews:
            int_lines.append(f"({i['interview_id']}, {i['application_id']}, '{i['interview_date']}')")
        f.write(",\n".join(int_lines) + ";\n")
        f.write("UNLOCK TABLES;\n\n")
        f.write("SET FOREIGN_KEY_CHECKS = 1;\n")

    print(f"Exported SQL insert statements to {output_sql}")

    # Summary statistics
    total_apps = len(applications)
    total_interviews = len(interviews)
    total_offers = sum(1 for a in applications if a["stage_reached"] == "offered")
    total_shortlisted = sum(1 for a in applications if a["stage_reached"] != "applied")

    print("\nRecruitment Funnel Summary:")
    print(f"Total Applications : {total_apps}")
    print(f"Total Shortlisted  : {total_shortlisted} ({total_shortlisted / total_apps * 100:.1f}%)")
    print(f"Total Interviews   : {total_interviews} ({total_interviews / total_apps * 100:.1f}%)")
    print(f"Total Offers Made  : {total_offers} ({total_offers / total_apps * 100:.1f}% overall conversion)")
    print(f"Interview to Offer : {total_offers / total_interviews * 100:.1f}%\n")

if __name__ == "__main__":
    main()

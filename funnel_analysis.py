import csv
import os
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def in_project(filename):
    return os.path.join(BASE_DIR, filename)


# Load and count recruitment data from clean_applications.csv
def load_data():
    companies = {}
    sectors = {}
    months = {}
    skills = {}

    # Skills held by each candidate
    candidate_skills = {}
    with open(in_project("candidate_skills.csv"), mode="r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            candidate_skills.setdefault(row["candidate_id"], []).append(row["skill_name"])

    total_applied = 0
    total_shortlisted = 0
    total_interviewed = 0
    total_offered = 0

    with open(in_project("clean_applications.csv"), mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            company = row["company_name"]
            sector = row["sector"]
            month = row["application_date"][:7]  # extract "YYYY-MM"

            had_interview = 1 if row["interview_date"].strip() != "" else 0
            had_offer = 1 if row["offer_made"].strip() == "1" else 0

            # Update overall counts
            total_applied += 1
            total_shortlisted += 1 if row["stage_reached"] != "applied" else 0
            total_interviewed += had_interview
            total_offered += had_offer

            # Count by company
            if company not in companies:
                companies[company] = {"applied": 0, "interviewed": 0, "offered": 0, "sector": sector}
            companies[company]["applied"] += 1
            companies[company]["interviewed"] += had_interview
            companies[company]["offered"] += had_offer

            # Count by sector
            if sector not in sectors:
                sectors[sector] = {"applied": 0, "interviewed": 0, "offered": 0}
            sectors[sector]["applied"] += 1
            sectors[sector]["interviewed"] += had_interview
            sectors[sector]["offered"] += had_offer

            # Count by month
            if month not in months:
                months[month] = {"applied": 0, "interviewed": 0, "offered": 0}
            months[month]["applied"] += 1
            months[month]["interviewed"] += had_interview
            months[month]["offered"] += had_offer

            # Count by candidate skill
            for skill in candidate_skills.get(row["candidate_id"], []):
                if skill not in skills:
                    skills[skill] = {"applied": 0, "interviewed": 0}
                skills[skill]["applied"] += 1
                skills[skill]["interviewed"] += had_interview

    return {
        "total_applied": total_applied,
        "total_shortlisted": total_shortlisted,
        "total_interviewed": total_interviewed,
        "total_offered": total_offered,
        "companies": companies,
        "sectors": sectors,
        "months": months,
        "skills": skills
    }


# Chart 1: Overall recruitment funnel
def plot_overall_pipeline(data):
    applied = data["total_applied"]
    interviewed = data["total_interviewed"]
    offered = data["total_offered"]
    shortlisted = data["total_shortlisted"]

    stages = ["Applied", "Shortlisted", "Interviewed", "Offered"]
    counts = [applied, shortlisted, interviewed, offered]

    colors = ["#2b5c8f", "#3a7ebf", "#5c9edc", "#2e7d32"]

    plt.figure(figsize=(8.5, 5))
    bars = plt.bar(stages, counts, color=colors, width=0.55)

    # Put numbers and percentage on top of each bar
    for bar, count in zip(bars, counts):
        pct = round(count / applied * 100, 1)
        plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 35,
                 f"{count:,}\n({pct}%)", ha="center", va="bottom", fontsize=10, fontweight="bold")

    plt.title("Dublin Corporate Recruitment Funnel (2023 - 2024)", fontsize=12, fontweight="bold", pad=15)
    plt.ylabel("Number of Applications")
    plt.ylim(0, max(counts) * 1.15)
    plt.grid(axis="y", linestyle="--", alpha=0.3)
    plt.tight_layout()
    plt.savefig(in_project("overall_pipeline.png"), dpi=200)
    plt.close()
    print("Saved: overall_pipeline.png")


# Chart 2: Top 15 companies by application volume
def plot_funnel_by_company(data):
    companies = data["companies"]

    # Sort companies by applications and get top 15
    sorted_companies = sorted(companies.items(), key=lambda x: x[1]["applied"], reverse=True)[:15]

    names = [c[0] for c in sorted_companies][::-1]
    apps = [c[1]["applied"] for c in sorted_companies][::-1]
    ints = [c[1]["interviewed"] for c in sorted_companies][::-1]
    offs = [c[1]["offered"] for c in sorted_companies][::-1]

    y = list(range(len(names)))
    height = 0.25

    plt.figure(figsize=(10, 8))
    plt.barh([p + height for p in y], apps, height=height, label="Applications", color="#3a7ebf")
    plt.barh(y, ints, height=height, label="Interviews", color="#e67e22")
    plt.barh([p - height for p in y], offs, height=height, label="Offers", color="#27ae60")

    plt.yticks(y, names, fontsize=9.5)
    plt.xlabel("Count")
    plt.title("Top 15 Dublin Employers by Hiring Volume", fontsize=12, fontweight="bold")
    plt.legend(loc="lower right")
    plt.grid(axis="x", linestyle="--", alpha=0.3)
    plt.tight_layout()
    plt.savefig(in_project("funnel_by_company.png"), dpi=200)
    plt.close()
    print("Saved: funnel_by_company.png")


# Chart 3: Offer conversion rates by company
def plot_conversion_rates(data):
    companies = data["companies"]

    # Only include companies with at least 15 applications
    rates_list = []
    for name, stats in companies.items():
        if stats["applied"] >= 15:
            rate = (stats["offered"] / stats["applied"]) * 100
            rates_list.append((name, rate))

    # Sort by conversion rate and take top 15
    rates_list.sort(key=lambda x: x[1], reverse=True)
    top_15 = rates_list[:15]

    names = [c[0] for c in top_15]
    rates = [c[1] for c in top_15]

    plt.figure(figsize=(11, 5.5))
    bars = plt.bar(names, rates, color="#2980b9", width=0.55)

    for bar, rate in zip(bars, rates):
        plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.15,
                 f"{rate:.1f}%", ha="center", va="bottom", fontsize=9, fontweight="bold")

    # Add red dashed line for the average of this dataset
    average = data["total_offered"] / data["total_applied"] * 100
    plt.axhline(average, color="#c0392b", linestyle="--", label=f"Dataset average ({average:.1f}%)")

    plt.title("Offer Conversion Rate by Company (min. 15 applications)", fontsize=12, fontweight="bold")
    plt.ylabel("Conversion Rate (%)")
    plt.ylim(0, max(rates) * 1.25)
    plt.xticks(rotation=40, ha="right", fontsize=9)
    plt.legend()
    plt.grid(axis="y", linestyle="--", alpha=0.3)
    plt.tight_layout()
    plt.savefig(in_project("conversion_rates.png"), dpi=200)
    plt.close()
    print("Saved: conversion_rates.png")


# Chart 4: Funnel breakdown by industry sector
def plot_sector_comparison(data):
    sectors = data["sectors"]

    # Sort sectors by application count
    sorted_sectors = sorted(sectors.items(), key=lambda x: x[1]["applied"], reverse=True)

    names = [s[0] for s in sorted_sectors]
    apps = [s[1]["applied"] for s in sorted_sectors]
    ints = [s[1]["interviewed"] for s in sorted_sectors]
    offs = [s[1]["offered"] for s in sorted_sectors]

    x = list(range(len(names)))
    width = 0.27

    plt.figure(figsize=(12, 6))
    plt.bar([i - width for i in x], apps, width=width, label="Applications", color="#2c3e50")
    plt.bar(x, ints, width=width, label="Interviews", color="#3498db")
    plt.bar([i + width for i in x], offs, width=width, label="Offers", color="#2ecc71")

    plt.xticks(x, names, rotation=35, ha="right", fontsize=9)
    plt.ylabel("Number of Applications")
    plt.title("Recruitment Funnel Distribution by Industry Sector", fontsize=12, fontweight="bold")
    plt.legend()
    plt.grid(axis="y", linestyle="--", alpha=0.3)
    plt.tight_layout()
    plt.savefig(in_project("sector_comparison.png"), dpi=200)
    plt.close()
    print("Saved: sector_comparison.png")


# Chart 5: Interview callback rate by candidate skill
def plot_skill_effectiveness(data):
    # Interview rate for applications made by candidates who hold each skill
    skills = [(name, st["interviewed"] / st["applied"] * 100)
              for name, st in data["skills"].items()]
    skills.sort(key=lambda x: x[1], reverse=True)

    names = [s[0] for s in skills][::-1]
    rates = [s[1] for s in skills][::-1]
    y = list(range(len(names)))

    plt.figure(figsize=(9.5, 7.5))
    bars = plt.barh(y, rates, color="#16a085", height=0.6)

    for bar, rate in zip(bars, rates):
        plt.text(bar.get_width() + 0.3, bar.get_y() + bar.get_height() / 2,
                 f"{rate:.1f}%", ha="left", va="center", fontsize=9, fontweight="bold")

    plt.yticks(y, names, fontsize=9.5)
    plt.xlabel("Interview Callback Rate (%)")
    plt.title("Candidate Skill Effectiveness (Interview Callback Rate %)", fontsize=12, fontweight="bold")
    plt.xlim(0, max(rates) * 1.18)
    plt.grid(axis="x", linestyle="--", alpha=0.3)
    plt.tight_layout()
    plt.savefig(in_project("skill_effectiveness.png"), dpi=200)
    plt.close()
    print("Saved: skill_effectiveness.png")


# Chart 6: Monthly recruitment trend
def plot_monthly_trend(data):
    months = data["months"]
    sorted_months = sorted(months.keys())

    apps = [months[m]["applied"] for m in sorted_months]
    ints = [months[m]["interviewed"] for m in sorted_months]
    offs = [months[m]["offered"] for m in sorted_months]

    plt.figure(figsize=(12, 6))
    plt.plot(sorted_months, apps, marker="o", color="#2980b9", linewidth=2.0, label="Applications")
    plt.plot(sorted_months, ints, marker="s", color="#e67e22", linewidth=1.8, label="Interviews")
    plt.plot(sorted_months, offs, marker="^", color="#27ae60", linewidth=1.6, label="Offers")

    # Add value labels to each month point
    for i in range(len(sorted_months)):
        plt.text(i, apps[i] + 3, str(apps[i]), ha="center", va="bottom", fontsize=8, color="#1f618d", fontweight="bold")
        plt.text(i, ints[i] + 2.5, str(ints[i]), ha="center", va="bottom", fontsize=7.5, color="#b95c13")
        plt.text(i, offs[i] - 4.5, str(offs[i]), ha="center", va="top", fontsize=7.5, color="#1e8449")

    # Note the partial final month (ends Oct 15, 2024)
    if sorted_months and sorted_months[-1] == "2024-10":
        last_idx = len(sorted_months) - 1
        plt.annotate("Partial month\n(ends Oct 15)", xy=(last_idx, apps[-1]),
                     xytext=(last_idx - 2.3, apps[-1] + 18),
                     arrowprops=dict(arrowstyle="->", color="#7f8c8d", lw=1.0),
                     fontsize=8, color="#555555", ha="center")

    plt.title("Monthly Recruitment Trend (2023 - 2024)", fontsize=12, fontweight="bold")
    plt.xlabel("Application Month")
    plt.ylabel("Count")
    plt.ylim(-8, max(apps) + 16)
    plt.xticks(rotation=45, ha="right", fontsize=8.5)
    plt.legend(loc="center left")
    plt.grid(True, linestyle="--", alpha=0.3)
    plt.tight_layout()
    plt.savefig(in_project("monthly_trend.png"), dpi=200)
    plt.close()
    print("Saved: monthly_trend.png")


# Main function
def main():
    print("Reading recruitment data from clean_applications.csv...")
    data = load_data()

    print("Generating charts...")
    plot_overall_pipeline(data)
    plot_funnel_by_company(data)
    plot_conversion_rates(data)
    plot_sector_comparison(data)
    plot_skill_effectiveness(data)
    plot_monthly_trend(data)

    print("\nAll charts generated successfully!")


if __name__ == "__main__":
    main()

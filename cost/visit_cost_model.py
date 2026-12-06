"""What-if: the cost of one research visit to the participant .

MODELED, not observed. Every number below is either a cited federal figure or a labeled
assumption that a study team should replace with its own. Nothing here is clinical evidence.

Cited figures (checked 2026-12-03):
  - Wages: BLS Occupational Employment and Wage Statistics, May 2025, all occupations, national
    hourly. 25th percentile $18.07, median $24.51 (series OEUN000000000000000000007 / ...08).
  - Mileage: IRS standard mileage rates, July 1 - Dec 31, 2026 (IR-2026-29): business 76 cents/mile
    (full cost of running a car), medical 23.5 cents/mile (fuel and oil only).
Assumptions (replace with your own): visit length, distance, drive time, parking, companion,
recovery days, hours per work day, study payment. See ASSUME below.

Run: python -I visit_cost_model.py   (writes out/visit_cost_scenarios.csv)
"""
import csv, pathlib

HERE = pathlib.Path(__file__).resolve().parent

WAGE = {"p25": 18.07, "median": 24.51}           # BLS OEWS May 2025, $/hour
MILE = {"medical": 0.235, "business": 0.76}      # IRS, Jul-Dec 2026, $/mile

ASSUME = {                       # labeled assumptions, not data
    "visit_hours": 3.0,
    "round_trip_miles": 30.0,
    "drive_hours_each_way": 0.75,
    "parking": 20.0,             # $ per visit; check your own site
    "work_hours_per_day": 8.0,
}

# Who is coming. recovery_days: days after the visit with little or no capacity (assumed;
# post-exertional malaise varies widely and no source sets one number).
PROFILES = {
    "A. No disability, works, drives self":
        dict(works=True, companion=False, recovery_days=0),
    "B. Energy-limiting illness, works, needs a driver":
        dict(works=True, companion=True, recovery_days=1),
    "C. Energy-limiting illness, cannot work, needs a driver":
        dict(works=False, companion=True, recovery_days=2),
}

# What the study offers. Each one is a lever a team controls.
OFFERS = {
    "Payment only ($100)":
        dict(payment=100, pays_mileage=False, pays_parking=False, pays_companion=False, home_visit=False),
    "Payment + mileage (business rate) + parking":
        dict(payment=100, pays_mileage=True, pays_parking=True, pays_companion=False, home_visit=False),
    "Payment + mileage + parking + companion's time":
        dict(payment=100, pays_mileage=True, pays_parking=True, pays_companion=True, home_visit=False),
    "Home visit + payment":
        dict(payment=100, pays_mileage=False, pays_parking=False, pays_companion=False, home_visit=True),
}


def visit_cost(p, o, wage):
    a = ASSUME
    travel_h = 0 if o["home_visit"] else 2 * a["drive_hours_each_way"]
    hours = a["visit_hours"] + travel_h                     # participant hours on visit day
    companion_h = hours if (p["companion"] and not o["home_visit"]) else 0
    miles = 0 if o["home_visit"] else a["round_trip_miles"]
    # A home visit is assumed to halve the recovery, not remove it (assumption).
    recovery = p["recovery_days"] * (0.5 if o["home_visit"] else 1)
    car_cost = miles * MILE["business"]                     # what the trip really costs the household
    parking = 0 if o["home_visit"] else a["parking"]
    lost_wages = (hours + recovery * a["work_hours_per_day"]) * wage if p["works"] else 0.0
    companion_wages = companion_h * wage
    cost = car_cost + parking + lost_wages + companion_wages
    paid = (o["payment"] + (car_cost if o["pays_mileage"] else 0) + (parking if o["pays_parking"] else 0)
            + (companion_wages if o["pays_companion"] else 0))
    return dict(participant_hours=hours, companion_hours=companion_h, recovery_days=recovery,
                out_of_pocket=round(car_cost + parking, 2), lost_wages=round(lost_wages, 2),
                companion_time_value=round(companion_wages, 2), total_cost=round(cost, 2),
                study_pays=round(paid, 2), net_to_participant=round(paid - cost, 2))


def main():
    rows = []
    for wname, wage in WAGE.items():
        for pname, p in PROFILES.items():
            for oname, o in OFFERS.items():
                r = visit_cost(p, o, wage)
                rows.append({"wage_basis": f"BLS {wname} ${wage}/h", "profile": pname, "offer": oname, **r})
    (HERE / "out").mkdir(exist_ok=True)
    with open(HERE / "out" / "visit_cost_scenarios.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        if r["wage_basis"].startswith("BLS p25"):
            print(f'{r["profile"][:48]:48} | {r["offer"][:46]:46} | cost {r["total_cost"]:7.2f} | pays {r["study_pays"]:7.2f} | net {r["net_to_participant"]:8.2f} | recovery {r["recovery_days"]}')


if __name__ == "__main__":
    main()

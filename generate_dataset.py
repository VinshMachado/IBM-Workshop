"""
generate_dataset.py
Generate a synthetic EV adoption dataset and save it to data/ev_data_raw.csv
"""
import numpy as np
import pandas as pd

np.random.seed(42)
N = 2000

MANUFACTURERS = ["Tata", "MG", "Hyundai", "Mahindra", "Ola Electric", "Ather", "Bajaj", "TVS"]
MODELS = {
    "Tata":      ["Nexon EV", "Tiago EV", "Punch EV"],
    "MG":        ["ZS EV", "Comet EV"],
    "Hyundai":   ["Kona Electric", "Ioniq 5"],
    "Mahindra":  ["XUV400", "BE 6e"],
    "Ola Electric": ["S1 Pro", "S1 Air"],
    "Ather":     ["450X", "450 Plus"],
    "Bajaj":     ["Chetak"],
    "TVS":       ["iQube"],
}
VEHICLE_CATEGORIES = ["2-Wheeler", "4-Wheeler"]
MANUFACTURER_CATEGORY = {
    "Tata": "4-Wheeler", "MG": "4-Wheeler", "Hyundai": "4-Wheeler",
    "Mahindra": "4-Wheeler", "Ola Electric": "2-Wheeler",
    "Ather": "2-Wheeler", "Bajaj": "2-Wheeler", "TVS": "2-Wheeler",
}
STATES = ["Maharashtra", "Karnataka", "Delhi", "Tamil Nadu", "Gujarat",
          "Rajasthan", "Uttar Pradesh", "West Bengal", "Telangana", "Kerala"]
CITIES_BY_STATE = {
    "Maharashtra":  ["Mumbai", "Pune", "Nagpur"],
    "Karnataka":    ["Bengaluru", "Mysuru"],
    "Delhi":        ["New Delhi", "Noida"],
    "Tamil Nadu":   ["Chennai", "Coimbatore"],
    "Gujarat":      ["Ahmedabad", "Surat"],
    "Rajasthan":    ["Jaipur", "Jodhpur"],
    "Uttar Pradesh":["Lucknow", "Kanpur"],
    "West Bengal":  ["Kolkata", "Howrah"],
    "Telangana":    ["Hyderabad", "Warangal"],
    "Kerala":       ["Kochi", "Thiruvananthapuram"],
}
CITY_TIERS = {"Mumbai": "Tier 1", "Bengaluru": "Tier 1", "New Delhi": "Tier 1",
              "Chennai": "Tier 1", "Hyderabad": "Tier 1", "Kolkata": "Tier 1",
              "Ahmedabad": "Tier 1", "Pune": "Tier 1",
              "Noida": "Tier 2", "Mysuru": "Tier 2", "Coimbatore": "Tier 2",
              "Surat": "Tier 2", "Jaipur": "Tier 2", "Lucknow": "Tier 2",
              "Nagpur": "Tier 2", "Howrah": "Tier 2",
              "Jodhpur": "Tier 3", "Kanpur": "Tier 3", "Warangal": "Tier 3",
              "Thiruvananthapuram": "Tier 3", "Kochi": "Tier 3"}
AGE_GROUPS = ["18-25", "26-35", "36-45", "46-55", "55+"]
ANNUAL_INCOMES = ["< 3 LPA", "3-6 LPA", "6-10 LPA", "10-20 LPA", "> 20 LPA"]
PRIMARY_USAGES = ["Daily Commute", "Office Travel", "Weekend Trips", "Rideshare/Taxi", "Delivery"]
HOME_CHARGING = ["Yes", "No"]
ADOPTION_DRIVERS = ["Cost Savings", "Environment", "Government Subsidies",
                    "Low Maintenance", "Technology Interest"]
PETROL_PRICES = ["< ₹90/L", "₹90-100/L", "₹100-110/L", "> ₹110/L"]

rows = []
for _ in range(N):
    manufacturer = np.random.choice(MANUFACTURERS)
    model_name   = np.random.choice(MODELS[manufacturer])
    vehicle_cat  = MANUFACTURER_CATEGORY[manufacturer]
    state        = np.random.choice(STATES)
    city         = np.random.choice(CITIES_BY_STATE[state])
    city_tier    = CITY_TIERS.get(city, "Tier 2")
    age_group    = np.random.choice(AGE_GROUPS, p=[0.15, 0.30, 0.25, 0.20, 0.10])
    income       = np.random.choice(ANNUAL_INCOMES, p=[0.10, 0.25, 0.30, 0.25, 0.10])
    usage        = np.random.choice(PRIMARY_USAGES, p=[0.40, 0.25, 0.15, 0.12, 0.08])
    home_chg     = np.random.choice(HOME_CHARGING, p=[0.55, 0.45])
    driver       = np.random.choice(ADOPTION_DRIVERS, p=[0.30, 0.25, 0.20, 0.15, 0.10])
    petrol       = np.random.choice(PETROL_PRICES, p=[0.10, 0.30, 0.40, 0.20])
    # fast charging time (hours) – 2-wheelers faster
    if vehicle_cat == "2-Wheeler":
        fast_charge = round(np.random.uniform(0.5, 3.0), 1)
        battery_cap = round(np.random.uniform(2.0, 5.5), 1)
        base_price  = np.random.uniform(80000, 160000)
    else:
        fast_charge = round(np.random.uniform(0.5, 8.0), 1)
        battery_cap = round(np.random.uniform(25, 82), 1)
        base_price  = np.random.uniform(1200000, 4500000)

    year = np.random.choice([2020, 2021, 2022, 2023, 2024],
                            p=[0.08, 0.12, 0.20, 0.30, 0.30])
    # small year-on-year price increase
    ex_price = round(base_price * (1 + 0.04 * (year - 2020)), 2)

    # introduce some missing / dirty values intentionally
    if np.random.random() < 0.03:
        income = np.nan
    if np.random.random() < 0.02:
        driver = np.nan
    if np.random.random() < 0.01:
        fast_charge = np.nan

    rows.append({
        "year": year,
        "state": state,
        "city": city,
        "city_tier": city_tier,
        "age_group": age_group,
        "annual_income": income,
        "primary_usage": usage,
        "home_charging_availability": home_chg,
        "primary_adoption_driver": driver,
        "petrol_price": petrol,
        "fast_charging_time_hours": fast_charge,
        "battery_capacity": battery_cap,
        "manufacturer": manufacturer,
        "model_name": model_name,
        "vehicle_category": vehicle_cat,
        "ex_showroom_price": ex_price,
    })

df = pd.DataFrame(rows)
# duplicate ~2 % rows
dup_idx = np.random.choice(df.index, size=int(N * 0.02), replace=False)
df = pd.concat([df, df.loc[dup_idx]], ignore_index=True)

import os
os.makedirs("data", exist_ok=True)
df.to_csv("data/ev_data_raw.csv", index=False)
print(f"Dataset saved -> data/ev_data_raw.csv  ({len(df)} rows, {df.shape[1]} columns)")

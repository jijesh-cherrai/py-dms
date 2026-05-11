#!/usr/bin/env python
"""Run: python seed_stocks.py  (from project root, .venv active)"""
import os, sys, random, django, time
from datetime import date, timedelta
from tqdm import tqdm

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
sys.path.insert(0, os.path.dirname(__file__))
django.setup()

from stocks.models import Stock

CARS = [
    # (make, model, variants)
    ("Maruti Suzuki", "Swift",      ["LXi", "VXi", "ZXi", "ZXi+"]),
    ("Maruti Suzuki", "Alto",       ["Std", "LXi", "VXi", "VXi+"]),
    ("Maruti Suzuki", "Baleno",     ["Sigma", "Delta", "Zeta", "Alpha"]),
    ("Maruti Suzuki", "Dzire",      ["LXi", "VXi", "ZXi", "ZXi+"]),
    ("Maruti Suzuki", "Wagon R",    ["LXi", "VXi", "ZXi", "ZXi+"]),
    ("Maruti Suzuki", "Vitara Brezza", ["LXi", "VXi", "ZXi", "ZXi+"]),
    ("Maruti Suzuki", "Ertiga",     ["LXi", "VXi", "ZXi", "ZXi+"]),
    ("Maruti Suzuki", "S-Cross",    ["Sigma", "Delta", "Zeta", "Alpha"]),
    ("Hyundai",       "i20",        ["Era", "Magna", "Sportz", "Asta"]),
    ("Hyundai",       "Creta",      ["E", "S", "SX", "SX(O)"]),
    ("Hyundai",       "Venue",      ["E", "S", "SX", "SX(O)"]),
    ("Hyundai",       "Verna",      ["E", "S", "SX", "SX(O)"]),
    ("Hyundai",       "Tucson",     ["GLS", "GL", "Premium"]),
    ("Hyundai",       "i10",        ["Era", "Magna", "Sportz", "Asta"]),
    ("Honda",         "City",       ["S", "V", "VX", "ZX"]),
    ("Honda",         "Amaze",      ["E", "S", "V", "VX"]),
    ("Honda",         "WR-V",       ["E", "S", "V", "VX"]),
    ("Honda",         "Jazz",       ["E", "S", "V", "VX"]),
    ("Honda",         "CR-V",       ["2WD", "4WD"]),
    ("Tata",          "Nexon",      ["XE", "XM", "XT", "XZ", "XZ+"]),
    ("Tata",          "Harrier",    ["XE", "XM", "XT", "XZ", "XZ+"]),
    ("Tata",          "Safari",     ["XE", "XM", "XT", "XZ", "XZ+"]),
    ("Tata",          "Tiago",      ["XE", "XM", "XT", "XZ"]),
    ("Tata",          "Altroz",     ["XE", "XM", "XT", "XZ"]),
    ("Mahindra",      "Scorpio",    ["S3", "S5", "S7", "S9", "S11"]),
    ("Mahindra",      "XUV500",     ["W3", "W5", "W7", "W9", "W11"]),
    ("Mahindra",      "XUV300",     ["W4", "W6", "W8", "W8(O)"]),
    ("Mahindra",      "Bolero",     ["SLX", "ZLX"]),
    ("Mahindra",      "Thar",       ["AX", "LX"]),
    ("Toyota",        "Innova",     ["E", "G", "GX", "VX"]),
    ("Toyota",        "Fortuner",   ["2WD", "4WD", "Legender"]),
    ("Toyota",        "Glanza",     ["G", "V"]),
    ("Toyota",        "Urban Cruiser", ["Mid", "High", "Premium"]),
    ("Kia",           "Seltos",     ["HTK", "HTK+", "HTX", "HTX+", "GTX+"]),
    ("Kia",           "Sonet",      ["HTE", "HTK", "HTK+", "HTX", "HTX+"]),
    ("Kia",           "Carnival",   ["Premium", "Prestige", "Limousine"]),
    ("Renault",       "Kwid",       ["STD", "RXE", "RXT", "Climber"]),
    ("Renault",       "Duster",     ["RXE", "RXL", "RXS", "RXZ"]),
    ("Renault",       "Triber",     ["RXE", "RXL", "RXT", "RXZ"]),
    ("Volkswagen",    "Polo",       ["Trendline", "Comfortline", "Highline"]),
    ("Volkswagen",    "Vento",      ["Trendline", "Comfortline", "Highline"]),
    ("Skoda",         "Rapid",      ["Rider", "Ambition", "Style"]),
    ("Skoda",         "Octavia",    ["Ambition", "Style", "L&K"]),
    ("Ford",          "EcoSport",   ["Ambiente", "Trend", "Titanium", "S"]),
    ("Ford",          "Figo",       ["Ambiente", "Trend", "Titanium"]),
    ("Nissan",        "Magnite",    ["XE", "XL", "XV", "XV Premium"]),
    ("MG",            "Hector",     ["Style", "Super", "Smart", "Sharp"]),
    ("MG",            "Astor",      ["Style", "Super", "Smart", "Sharp"]),
]

COLOURS     = ["White", "Silver", "Grey", "Black", "Red", "Blue", "Brown", "Beige", "Green"]
FUELS       = ["Petrol", "Diesel", "CNG", "Petrol", "Petrol", "Diesel"]  # weighted
TRANS       = ["Manual", "Manual", "Manual", "Automatic"]                 # weighted
STATUSES    = ["in_stock", "in_stock", "in_stock", "sold", "booked"]      # weighted
CITIES      = ["Mumbai", "Pune", "Delhi", "Bangalore", "Hyderabad", "Chennai", "Kolkata", "Ahmedabad"]
STATES      = ["MH", "DL", "KA", "TN", "TS", "WB", "GJ"]


def rand_reg(state):
    return f"{state}{random.randint(1,99):02d}{random.choice('ABCDEFGHJKLMNPQRSTUVWXYZ')}{random.choice('ABCDEFGHJKLMNPQRSTUVWXYZ')}{random.randint(1000,9999)}"


def rand_date(start_year, end_year):
    start = date(start_year, 1, 1)
    end   = date(end_year, 12, 31)
    delta = (end - start).days
    return start + timedelta(days=random.randint(0, delta))


def build_stocks(n=200):
    objs = []
    for _ in range(n):
        make, model, variants = random.choice(CARS)
        variant   = random.choice(variants)
        year      = random.randint(2012, 2024)
        month     = random.randint(1, 12)
        fuel      = random.choice(FUELS)
        trans     = random.choice(TRANS)
        colour    = random.choice(COLOURS)
        status    = random.choice(STATUSES)
        city      = random.choice(CITIES)
        state     = random.choice(STATES)
        km        = random.randint(5000, 150000)
        buy_price = random.randint(150000, 2000000)
        sell_price= int(buy_price * random.uniform(1.05, 1.25))
        reg_date  = rand_date(year, min(year + 1, 2024))
        ins_exp   = rand_date(2025, 2027)
        v_cat     = random.choice(["private", "commercial"])
        s_cat     = random.choice(["retail", "offload"])
        owners    = random.randint(1, 4)

        objs.append(Stock(
            stock_status         = status,
            dealer_id            = random.randint(1, 5),
            vehicle_category     = v_cat,
            stock_category       = s_cat,
            make                 = make,
            model                = model,
            variant              = variant,
            registration_number  = rand_reg(state),
            registration_date    = reg_date,
            registration_city    = city,
            manufacture_year     = year,
            manufacture_month    = month,
            colour               = colour,
            kilo_meter           = km,
            no_of_owner          = owners,
            insurance            = "Comprehensive",
            insurance_exp_date   = ins_exp,
            fuel_type            = fuel,
            transmission_type    = trans,
            purchase_price       = buy_price,
            selling_price        = sell_price,
            seating_capacity     = random.choice([5, 5, 5, 7, 8]),
        ))
    return objs


if __name__ == "__main__":
    count      = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    batch_size = 50

    print(f"Inserting {count} stocks in batches of {batch_size}...")
    all_stocks = build_stocks(count)
    batches    = [all_stocks[i:i + batch_size] for i in range(0, len(all_stocks), batch_size)]

    start = time.perf_counter()
    for batch in tqdm(batches, desc="Seeding", unit="batch", colour="green"):
        Stock.objects.bulk_create(batch)
    elapsed = time.perf_counter() - start

    print(f"\nDone in {elapsed:.2f}s — total stocks in DB: {Stock.objects.count()}")

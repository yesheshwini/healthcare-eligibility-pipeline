import os
import pandas as pd
import re
from datetime import datetime
from config import PARTNER_CONFIG

def format_phone(phone):
    if pd.isna(phone):
        return None
    digits = re.sub(r"\D", "", phone)
    if len(digits) == 10:
        return f"{digits[:3]}-{digits[3:6]}-{digits[6:]}"
    return None

def parse_date(date_str, fmt):
    try:
        return datetime.strptime(date_str, fmt).strftime("%Y-%m-%d")
    except Exception:
        return None

def process_partner(config):
    df = pd.read_csv(config["file_path"], delimiter=config["delimiter"], dtype=str)
    df = df.rename(columns=config["column_mapping"])
    df = df[list(config["column_mapping"].values())]

    df["first_name"] = df["first_name"].str.title()
    df["last_name"] = df["last_name"].str.title()
    df["email"] = df["email"].str.lower()
    df["dob"] = df["dob"].apply(lambda x: parse_date(x, config["date_format"]))
    df["phone"] = df["phone"].apply(format_phone)
    df["partner_code"] = config["partner_code"]

    df = df[df["external_id"].notna()]
    return df

def run_pipeline():
    frames = [process_partner(cfg) for cfg in PARTNER_CONFIG.values()]
    return pd.concat(frames, ignore_index=True)

if __name__ == "__main__":
    final_df = run_pipeline()
    os.makedirs("output", exist_ok=True)
    final_df.to_csv("output/unified_eligibility.csv", index=False)
    print("Pipeline executed successfully.")
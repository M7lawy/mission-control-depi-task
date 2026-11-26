"""Data module: turn the raw file into the clean table (contract C1).   Step 2

Run:  python -m src.data.prepare
"""
import json

import pandas as pd

from src.common import CLEAN_COLUMNS, CLEAN_FILE, QUALITY_FILE, RAW_API_FILE


def load_raw(path=RAW_API_FILE):
    """Already done: read the raw file."""
    return pd.read_csv(path)


def check_columns(df):
    """Raise ValueError, naming the column, if a column the clean table needs is missing."""
    # TODO: which of CLEAN_COLUMNS must already be in the raw file? (Class is not one of them.)

    required_cols = [col for col in CLEAN_COLUMNS if col != "Class"]
    for col in required_cols:
        if col not in df.columns:
            raise ValueError(f"Missing required column: {col}")
        


def clean(df):
    """Return the clean table. Do not change the DataFrame that was passed in."""
    # TODO 1: work on a copy.
    # TODO 2: find the missing values. Fill the missing PayloadMass. A blank LandingPad stays blank.
    # TODO 3: add Class: 1 if the first stage landed, 0 if not.
    #         Look at df["Outcome"].value_counts() first, and read docs/requirements.md.
    # TODO 4: make Block a whole number and the True/False columns booleans.
    # TODO 5: return exactly the columns in CLEAN_COLUMNS, in that order.

    cleaned = df.copy()

    cleaned["PayloadMass"] = cleaned["PayloadMass"].fillna(cleaned["PayloadMass"].mean())

    cleaned["Class"] = cleaned["Outcome"].astype(str).str.startswith("True").astype(int)


    cleaned["Block"] = cleaned["Block"].astype(int)
    bool_cols = ["GridFins", "Reused", "Legs"]
    for col in bool_cols:
        if col in cleaned.columns:
            cleaned[col] = cleaned[col].astype(bool)

    return cleaned[CLEAN_COLUMNS]


def build_report(raw, table):
    """Return {"rows_in": int, "rows_out": int, "missing_filled": {column: count}, "notes": [str]}."""
    # TODO
    missing_filled = {}
    notes = []

    for col in table.columns:
        if col in raw.columns:
            filled = int(raw[col].isna().sum() - table[col].isna().sum())
            if filled > 0:
                missing_filled[col] = filled

    if "PayloadMass" in missing_filled:
        notes.append(f"Filled {missing_filled['PayloadMass']} missing PayloadMass values with column mean.")
    if "LandingPad" in table.columns and table["LandingPad"].isna().sum() > 0:
        notes.append(f"Left {int(table['LandingPad'].isna().sum())} missing LandingPad values blank.")
    if "Class" in table.columns and "Class" not in raw.columns:
        notes.append("Derived binary Class target column from Outcome.")

    return {
        "rows_in": int(len(raw)),
        "rows_out": int(len(table)),
        "missing_filled": missing_filled,
        "notes": notes,
    }


def main(raw_path=RAW_API_FILE, clean_path=CLEAN_FILE, report_path=QUALITY_FILE):
    """Already done: check, clean, then save. Nothing is saved if a step fails."""
    raw = load_raw(raw_path)
    check_columns(raw)
    table = clean(raw)
    report = build_report(raw, table)
    clean_path.parent.mkdir(parents=True, exist_ok=True)
    table.to_csv(clean_path, index=False)
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"Saved {len(table)} rows to {clean_path}")


if __name__ == "__main__":
    main()

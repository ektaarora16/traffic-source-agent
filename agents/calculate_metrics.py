import pandas as pd
import numpy as np
from state import TrafficState
from helpers import find_col

def calculate_metrics(state: TrafficState) -> TrafficState:
    df = state["df"]

    MONTHS = ["jan","feb","march","april","may","june",
              "july","aug","sep","oct","nov","dec"]

    for table in state["tables"]:
        c = table["cols"]

        month_col = find_col(c, "month")
        y23_col = find_col(c, "2023")
        y24_col = find_col(c, "2024")
        y25_col = find_col(c, "2025")
        yoy_col = find_col(c, "yoy")
        lm_col = find_col(c, "lm")

        if None in (month_col, y23_col, y24_col, y25_col, yoy_col, lm_col):
            continue

        prev_2025 = None
        pct_change_row = None

        total_2023 = 0
        total_2024 = 0

        for r in range(table["start"], table["end"] + 1):
            label = str(df.iat[r, month_col]).strip().lower()

            v23 = pd.to_numeric(df.iat[r, y23_col], errors="coerce")
            v24 = pd.to_numeric(df.iat[r, y24_col], errors="coerce")
            v25 = pd.to_numeric(df.iat[r, y25_col], errors="coerce")

            if label == "% change":
                pct_change_row = r
                continue

            if label not in MONTHS:
                continue

            # ---------- TOTALS ----------
            if pd.notna(v23):
                total_2023 += v23
            if pd.notna(v24):
                total_2024 += v24

            # ---------- YOY ----------
            if pd.notna(v23) and pd.notna(v24) and v23 != 0:
                df.iat[r, yoy_col] = round((v24 - v23) / v23, 4)

            # ---------- LM ----------
            if prev_2025 is not None and pd.notna(v25) and prev_2025 != 0:
                df.iat[r, lm_col] = round((v25 - prev_2025) / prev_2025, 4)

            if pd.notna(v25):
                prev_2025 = v25

        # ---------- TOTAL % CHANGE ----------
        if pct_change_row is not None and total_2023 != 0:
            df.iat[pct_change_row, y24_col] = round(
                (total_2024 - total_2023) / total_2023, 4
            )
            df.iat[pct_change_row, yoy_col] = ""
            df.iat[pct_change_row, lm_col] = ""

    state["df"] = df
    return state

import pandas as pd
from state import TrafficState
from helpers import is_header_row

def locate_tables(state: TrafficState) -> TrafficState:
    df = state["df"]
    tables = []
    i = 0

    while i < len(df):
        if is_header_row(df.iloc[i]):
            headers = df.iloc[i].tolist()
            col_map = {
                str(h).strip().lower(): idx
                for idx, h in enumerate(headers)
                if pd.notna(h)
            }

            j = i + 1
            while j < len(df) and not df.iloc[j].isna().all():
                j += 1

            tables.append({
                "header_row": i,
                "start": i + 1,
                "end": j - 1,
                "cols": col_map
            })
            i = j
        else:
            i += 1

    if not tables:
        raise ValueError("❌ No tables detected")

    state["tables"] = tables
    return state

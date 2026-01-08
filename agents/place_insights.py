import pandas as pd
from state import TrafficState


def place_insights(state: TrafficState) -> TrafficState:
    df = state["df"]

    for idx, table in enumerate(state["tables"], start=1):
        text = state["insights"].get(idx)
        if not text:
            continue

        header_row = table["header_row"]

        # Find last used column in the header row
        last_col = max(
            i for i, v in enumerate(df.iloc[header_row]) if pd.notna(v)
        )
        insight_col = last_col + 1

        # Ensure column exists
        while df.shape[1] <= insight_col:
            df[df.shape[1]] = ""

        # Place header
        df.iat[header_row, insight_col] = "Insights"

        # Place the full paragraph in ONE cell (just below header)
        df.iat[header_row + 1, insight_col] = text

    state["df"] = df
    return state

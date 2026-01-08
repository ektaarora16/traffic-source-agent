from openpyxl.cell.cell import MergedCell
from state import TrafficState
from config import OUTPUT_FILE

def write_output(state: TrafficState) -> TrafficState:
    ws = state["ws"]
    df = state["df"]

    for r in range(df.shape[0]):
        for c in range(df.shape[1]):
            cell = ws.cell(row=r + 1, column=c + 1)
            if isinstance(cell, MergedCell):
                continue
            cell.value = df.iat[r, c]

    state["wb"].save(OUTPUT_FILE)
    print(f"✅ Output generated: {OUTPUT_FILE}")
    return state


from openpyxl import load_workbook
import pandas as pd
from state import TrafficState
from config import INPUT_FILE, INPUT_SHEET

def load_excel(state: TrafficState) -> TrafficState:
    wb = load_workbook(INPUT_FILE)
    ws = wb[INPUT_SHEET]

    state["wb"] = wb
    state["ws"] = ws
    state["df"] = pd.DataFrame(ws.values)
    state["tables"] = []
    state["insights"] = {}

    return state

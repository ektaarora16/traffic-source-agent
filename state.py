# state.py

import pandas as pd
from typing import TypedDict, List, Dict

class TrafficState(TypedDict):
    df: pd.DataFrame
    wb: object
    ws: object
    tables: List[Dict]
    insights: Dict[int, str]

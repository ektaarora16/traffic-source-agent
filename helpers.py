# helpers.py

import pandas as pd

def is_header_row(row):
    row = [str(x).lower() if x is not None else "" for x in row]
    return any("month" in c for c in row) and sum("202" in c for c in row) >= 2


def find_col(col_map, keyword):
    for name, idx in col_map.items():
        if keyword in name:
            return idx
    return None

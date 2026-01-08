from langgraph.graph import StateGraph, END
from state import TrafficState

from agents.load_excel import load_excel
from agents.locate_tables import locate_tables
from agents.calculate_metrics import calculate_metrics
from agents.generate_insights import generate_insights
from agents.place_insights import place_insights
from agents.write_output import write_output

def build_graph():
    g = StateGraph(TrafficState)

    g.add_node("load_excel", load_excel)
    g.add_node("locate_tables", locate_tables)
    g.add_node("calculate_metrics", calculate_metrics)
    g.add_node("generate_insights", generate_insights)
    g.add_node("place_insights", place_insights)
    g.add_node("write_output", write_output)

    g.set_entry_point("load_excel")
    g.add_edge("load_excel", "locate_tables")
    g.add_edge("locate_tables", "calculate_metrics")
    g.add_edge("calculate_metrics", "generate_insights")
    g.add_edge("generate_insights", "place_insights")
    g.add_edge("place_insights", "write_output")
    g.add_edge("write_output", END)

    return g.compile()

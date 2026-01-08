from langchain_community.chat_models import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from state import TrafficState
from config import OLLAMA_MODEL


def generate_insights(state: TrafficState) -> TrafficState:
    llm = ChatOllama(
        model=OLLAMA_MODEL,
        temperature=0.0
    )

    insights = {}

    for idx, table in enumerate(state["tables"], start=1):
        sub_df = state["df"].iloc[table["start"]:table["end"] + 1]

        prompt = ChatPromptTemplate.from_messages([
            ("system",
             "You are a senior DIGITAL MARKETING ANALYST. "
             "Do NOT calculate or invent percentages or numbers. "
             "Do NOT use bullet points, numbering, or headings. "
             "Write in a professional executive tone."),
            ("user", f"""
Write ONE concise professional paragraph summarizing the data below.

Guidelines:
- Single paragraph only
- No bullet points
- No numbering
- No emojis
- Mention overall YOY direction, month-wise movement, and any anomalies or seasonality
- Base insights ONLY on visible trends in the data

DATA:
{sub_df.to_string(index=False)}
""")
        ])

        response = llm.invoke(prompt.format_messages())
        insights[idx] = response.content.strip()

    state["insights"] = insights
    return state

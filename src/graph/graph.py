from langgraph.graph import StateGraph, END

from src.graph.state import WeatherState
from src.graph.nodes import (
    weather_node,
    advice_node,
    vacation_node
)


builder = StateGraph(WeatherState)

builder.add_node("weather", weather_node)
builder.add_node("advice", advice_node)
builder.add_node("vacation", vacation_node)

builder.set_entry_point("weather")

builder.add_edge("weather", "advice")
builder.add_edge("advice", "vacation")
builder.add_edge("vacation", END)

weather_graph = builder.compile()
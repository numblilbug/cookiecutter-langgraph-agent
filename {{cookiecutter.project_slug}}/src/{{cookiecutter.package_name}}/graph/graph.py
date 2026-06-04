from langgraph.graph import END, START, StateGraph

from {{ cookiecutter.package_name }}.graph.state import GraphState
from {{ cookiecutter.package_name }}.nodes import example_node


def build_graph():
    builder = StateGraph(GraphState)
    builder.add_node("example", example_node)
    builder.add_edge(START, "example")
    builder.add_edge("example", END)
    return builder.compile()

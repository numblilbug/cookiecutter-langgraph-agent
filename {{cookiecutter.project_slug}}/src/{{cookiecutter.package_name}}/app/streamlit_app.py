from dotenv import load_dotenv

load_dotenv()

import streamlit as st

from {{ cookiecutter.package_name }}.graph.graph import build_graph

st.set_page_config(page_title="{{ cookiecutter.project_name }}", layout="wide")
st.title("{{ cookiecutter.project_name }}")

if prompt := st.chat_input("Say something"):
    graph = build_graph()
    result = graph.invoke({"messages": [("user", prompt)]})
    st.write(result)

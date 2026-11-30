"""Lab 2: Loan Evaluator.

Run with: streamlit run app.py
"""
import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

from src.main import main

LAB = Path(__file__).resolve().parent
MODELS = ["claude-opus-5-5", "claude-sonnet-5-5", "claude-haiku-5-5"]

load_dotenv(LAB / ".env")
st.set_page_config(page_title="Loan Evaluator", layout="centered")
css = (LAB / "style" / "final.css").read_text(encoding="utf-8")
st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)

# Header
_, middle, _ = st.columns([2, 1, 2])
middle.image(str(LAB / "image" / "logo.png"))
st.markdown("<p class='lab-title'>Loan Evaluator</p>", unsafe_allow_html=True)
st.markdown("<p class='lab-subtitle'>Five C's of Credit with Claude Agent SDK</p>", unsafe_allow_html=True)
st.divider()

# Sidebar
default_model = os.getenv("CLAUDE_MODEL")
with st.sidebar:
    st.header("Solutions Scope")
    st.selectbox("Application", ["Lab 2: Loan Evaluator"])
    model = st.selectbox(
        "Claude model",
        MODELS,
        index=MODELS.index(default_model) if default_model in MODELS else 0,
    )
    st.selectbox("Framework", ["Claude Agent SDK"])
    if st.button("Clear/Reset"):
        st.session_state.clear()
        st.rerun()
    st.write("Classroom practice only. Not for real lending decisions.")

main(model)

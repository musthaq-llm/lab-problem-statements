"""Loan Evaluator: the Streamlit screen.

Run with: streamlit run app.py
"""
from pathlib import Path

import streamlit as st

# TODO: Import your functions from src when they are ready.
# from src.document_reader import read_document
# from src.evaluator import score_application
# from src.scoring import calculate_total, choose_decision, evidence_is_in_document

LAB = Path(__file__).resolve().parent

st.set_page_config(page_title="Loan Evaluator", layout="centered")
st.image(str(LAB / "image" / "logo.png"), width=130)
st.title("Loan Evaluator")
st.caption("Classroom practice only. Not for real lending decisions.")

# TODO 1: Load the API key from .env and the rules from configuration/rubric.json.
# TODO 2: Let the user upload one PDF or DOCX file.
# TODO 3: Add an Evaluate button. When it is clicked, read and score the document.
# TODO 4: Show each score and its evidence sentence.
# TODO 5: Show the total out of 100 and the decision.
# TODO 6: Add a button to download the result as JSON.
# TODO 7: Show a clear message when something goes wrong.

st.info("This app is not built yet. Follow the steps in README.md.")

"""The Loan Evaluator screen."""
import hashlib
import json
import os
from pathlib import Path

import streamlit as st

from src.document_reader import read_document
from src.evaluator import score_application
from src.scoring import calculate_total, choose_decision
from src.validate import evidence_is_valid

LAB = Path(__file__).resolve().parent.parent
RUBRIC = LAB / "configuration" / "rubric.json"
SAMPLES = LAB / "input-documents"


def get_api_key():
    key = os.getenv("ANTHROPIC_API_KEY", "").strip()
    if key and key != "your-api-key-here":
        return key
    return st.text_input("Enter Claude API Key", type="password").strip()


def choose_application():
    """Return the file name and contents of one application."""
    source = st.radio("Loan application", ["Upload a file", "Use a sample"], horizontal=True)
    if source == "Use a sample":
        paths = sorted(SAMPLES.glob("*.pdf")) + sorted(SAMPLES.glob("*.docx"))
        name = st.selectbox("Choose a sample", [path.name for path in paths])
        return name, (SAMPLES / name).read_bytes()
    uploaded = st.file_uploader("Upload a PDF or DOCX file", type=["pdf", "docx"])
    if uploaded:
        return uploaded.name, uploaded.getvalue()
    return None, None


def evaluate(file_name, file_bytes, api_key, model):
    rubric = json.loads(RUBRIC.read_text(encoding="utf-8"))
    text = read_document(file_name, file_bytes)
    scores = score_application(text, rubric, api_key, model)
    total = calculate_total(scores, rubric)
    result = {
        "document": file_name,
        "scores": scores,
        "total": total,
        "decision": choose_decision(scores, total, rubric),
    }
    return result, text


def show_result(result, text):
    left, right = st.columns(2)
    left.metric("Total", f"{result['total']:g} / 100")
    right.metric("Decision", result["decision"])
    if result["scores"]["Capacity"]["score"] == 1:
        st.warning("Capacity scored 1, so the decision is Decline.")

    for name, item in result["scores"].items():
        with st.container(border=True):
            st.subheader(f"{name}: {item['score']} / 5")
            st.caption("Evidence")
            st.text(item["evidence"])
            if not evidence_is_valid(item["score"], item["evidence"], text):
                st.error("This sentence was not found in the document.")

    st.download_button(
        "Download result",
        json.dumps(result, indent=2, ensure_ascii=False),
        file_name=f"{Path(result['document']).stem}_result.json",
        mime="application/json",
    )


def main(model):
    api_key = get_api_key()
    file_name, file_bytes = choose_application()

    if st.button("Evaluate", type="primary", disabled=not (api_key and file_bytes)):
        st.session_state.pop("result", None)
        try:
            with st.spinner("Evaluating the application..."):
                result, text = evaluate(file_name, file_bytes, api_key, model)
            st.session_state["result"] = (file_id(file_name, file_bytes, model), result, text)
        except (ValueError, RuntimeError) as error:
            st.error(str(error))

    saved = st.session_state.get("result")
    if saved and file_bytes and saved[0] == file_id(file_name, file_bytes, model):
        show_result(saved[1], saved[2])


def file_id(file_name, file_bytes, model):
    """Identify the file and model, so an old result is never shown for a new file."""
    return file_name, hashlib.sha256(file_bytes).hexdigest(), model

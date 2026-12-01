"""The chat screen for task 4.3."""
import os

import streamlit as st

from src.agent import chat


def get_api_key():
    key = os.getenv("ANTHROPIC_API_KEY", "").strip()
    if key and key != "your-api-key-here":
        return key
    return st.text_input("Enter Claude API Key", type="password").strip()


def chat_with_claude(model):
    api_key = get_api_key()
    messages = st.session_state.setdefault("messages", [])
    history = st.container()
    prompt = st.chat_input("Ask Claude to add or show records", disabled=not api_key)

    with history:
        for role, content in messages:
            st.chat_message(role).markdown(content)
        if prompt:
            st.chat_message("user").markdown(prompt)
            try:
                with st.spinner("Claude is working..."):
                    session_id = st.session_state.get("session_id")
                    answer, session_id = chat(prompt, session_id, api_key, model)
            except RuntimeError as error:
                st.error(str(error))
            else:
                st.session_state["session_id"] = session_id
                messages += [("user", prompt), ("assistant", answer)]
                st.chat_message("assistant").markdown(answer)

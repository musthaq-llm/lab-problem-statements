"""The Sales Database screen."""
import streamlit as st

from src.chat import chat_with_claude
from src.forms import add_records, browse_records


def main(model):
    add, browse, chat = st.tabs(["Add records", "Browse records", "Chat with Claude"])
    try:
        # The chat runs first, so a new record from Claude also appears in the other tabs.
        with chat:
            chat_with_claude(model)
        with add:
            add_records()
        with browse:
            browse_records()
    except RuntimeError as error:
        st.error(str(error))

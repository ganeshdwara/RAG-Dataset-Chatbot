
import streamlit as st

from src.chatbot import get_chatbot_response

st.set_page_config(
    page_title="College FAQ Chatbot",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 College FAQ Chatbot")

st.write(
    "Ask questions about college admissions, "
    "courses, fees, facilities and more."
)

st.caption("Powered by RAG, Sentence Transformers, FAISS and Groq.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:
    st.header("Chat Settings")

    if st.button("Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.info("This chatbot answers using the supplied FAQ dataset.")

# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

        if message.get("sources"):
            with st.expander("View Retrieved Sources"):

                for i, source in enumerate(message["sources"], start=1):
                    st.write(f"Source {i}")
                    st.write(source["text"])
                    st.caption(
                        f"FAISS distance: {source['distance']:.4f}"
                    )

# Chat input
if prompt := st.chat_input("Ask your question here..."):

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):

        with st.spinner("Searching and generating answer..."):

            try:
                answer, sources = get_chatbot_response(prompt)

                st.write(answer)

                if sources:
                    with st.expander("View Retrieved Sources"):

                        for i, source in enumerate(sources, start=1):
                            st.write(f"Source {i}")
                            st.write(source["text"])
                            st.caption(
                                f"FAISS distance: {source['distance']:.4f}"
                            )

            except Exception as e:
                answer = "Sorry, something went wrong while processing your question."
                sources = []
                st.error(f"Error: {e}")

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "sources": sources
    })

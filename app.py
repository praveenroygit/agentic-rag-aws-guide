import streamlit as st
from src.orchestrator import AgenticRAGOrchestrator

st.set_page_config(
    page_title="Agentic RAG Assistant (AWS Guide)",
    layout="wide"
)

st.title("🤖 Agentic RAG Assistant")
st.caption("Grounded strictly in the AWS Prescriptive Guidance document")

# Initialize orchestrator
if "orchestrator" not in st.session_state:
    st.session_state.orchestrator = AgenticRAGOrchestrator()

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
query = st.chat_input("Ask a question about RAG options on AWS")

if query:
    # Show user message
    st.session_state.messages.append(
        {"role": "user", "content": query}
    )
    with st.chat_message("user"):
        st.markdown(query)

    # Generate answer
    with st.chat_message("assistant"):
        with st.spinner("Thinking with agents..."):
            answer = st.session_state.orchestrator.run(query)
            st.markdown(answer)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

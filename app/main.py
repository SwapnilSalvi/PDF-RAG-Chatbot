import streamlit as st
from pdf_utils import load_pdf, chunk_text
from vector_store import create_vector_db
from llm import load_llm
from rag_chain import build_rag_chain
from langchain_core.runnables import RunnableLambda

# Init memory
if "chat_history" not in st.session_state:
    st.session_state.chat_history = ""

st.title("📄 PDF RAG Chatbot")

uploaded_file = st.file_uploader("Upload your PDF", type="pdf")

if uploaded_file:
    text = load_pdf(uploaded_file)
    chunks = chunk_text(text)

    db = create_vector_db(chunks)
    retriever = db.as_retriever()

    llm = load_llm()

    rag_chain = build_rag_chain(
        retriever,
        llm,
        st.session_state.get("chat_history", "")
    )

    query = st.text_input("Ask a question:")

    if query:
        # Update history BEFORE
        st.session_state.chat_history += f"User: {query}\n"

        response = rag_chain.invoke(query)

        # Extract content
        answer = response.content if hasattr(response, "content") else str(response)

        clean_response = answer.split("AI:")[-1].strip()

        st.session_state.chat_history += f"Bot: {clean_response}\n"

        st.write("🤖:", clean_response)

        st.write("### Conversation")
        st.text(st.session_state.chat_history)
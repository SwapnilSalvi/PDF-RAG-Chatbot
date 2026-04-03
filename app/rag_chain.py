from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
import streamlit as st


def format_docs(docs):
    return "\n".join([d.page_content for d in docs])


def build_rag_chain(retriever, llm, chat_history):

    prompt = ChatPromptTemplate.from_template("""
You are a helpful AI assistant.

Use the context AND chat history to answer the question.

Chat History:
{chat_history}

Context:
{context}

Question:
{question}

Answer:
""")

    rag_chain = (
        {
            "context": retriever | format_docs,
            "question": RunnablePassthrough(),
            "chat_history": lambda x: chat_history
        }
        | prompt
        | llm
    )

    return rag_chain
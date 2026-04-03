from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings


def create_vector_db(chunks):
    embedding = HuggingFaceEmbeddings()
    return FAISS.from_texts(chunks, embedding)
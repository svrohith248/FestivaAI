from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
import os

def build_rag():

    all_docs = []

    # Load all files from data folder
    for file in os.listdir("data"):
        if file.endswith(".txt"):
            loader = TextLoader(f"data/{file}")
            documents = loader.load()
            all_docs.extend(documents)

    # Split into chunks
    splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    docs = splitter.split_documents(all_docs)

    # Create embeddings
    embeddings = HuggingFaceEmbeddings()

    # Create vector DB
    db = FAISS.from_documents(docs, embeddings)

    return db
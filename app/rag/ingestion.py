from langchain_community.document_loaders import (
    PyPDFLoader, WebBaseLoader, TextLoader
)
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from app.rag.llm import  get_embedding
import tempfile, os

def ingest(source_type: str, source_path_or_url: str, api_key: str):
    # 1. Load
    if source_type == "pdf":
        loader = PyPDFLoader(source_path_or_url)
    elif source_type == "txt":
        loader = TextLoader(source_path_or_url)
    else:
        loader = WebBaseLoader(source_path_or_url)

    documents = loader.load()

    # 2. Split
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=750,
        chunk_overlap=100
    )
    chunks = splitter.split_documents(documents)

    # 3. Embed & store
    embedding = get_embedding(api_key)
    Chroma.from_documents(
        chunks,
        embedding=embedding,
        collection_name="kbase",
        persist_directory="./app/db/chroma",
    )

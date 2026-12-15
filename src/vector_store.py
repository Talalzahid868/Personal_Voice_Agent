from pathlib import Path
from langchain_community.vectorstores import FAISS
from src.embeddings import get_embeddings

VECTORSTORE_PATH="vectorstore/personal_db"

def create_vector_store(chunk):
    if not chunk:
        raise ValueError("No document chunks found")
    
    em=get_embeddings()
    vector_db=FAISS.from_documents(documents=chunk,embedding=em)
    Path(VECTORSTORE_PATH).parent.mkdir(parents=True,exist_ok=True)
    vector_db.save_local(VECTORSTORE_PATH)
    print("FAISS DB created successfully")

    return vector_db

def load_vector_store():
    if not Path(VECTORSTORE_PATH+"/index.faiss").exists():
        raise FileNotFoundError("FAISS DB not created. first run build_kb.py")

    em=get_embeddings()
    vector_db=FAISS.load_local(VECTORSTORE_PATH,em,allow_dangerous_deserialization=True)

    return vector_db



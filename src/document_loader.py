from pathlib import Path
import json

from docx import Document as DocxDocument
from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader,TextLoader

def load_documents(folder_path="data"):
    documents=[]
    folder=Path(folder_path)
    if not folder.exists():
        raise FileNotFoundError(f"Folder not found: {folder_path}")
    for file_path in folder.rglob("*"):
        if not file_path.is_file():
            continue
        suffix=file_path.suffix.lower()
        try:
            if suffix==".pdf":
                loader=PyPDFLoader(str(file_path))
                loaded_docs=loader.load()
                for doc in loaded_docs:
                    doc.metadata["source"]=str(file_path)
                documents.extend(loaded_docs)
            elif suffix in [".txt",".md"]:
                loader=TextLoader(str(file_path),encoding="utf-8")
                loaded_docs=loader.load()
                for doc in loaded_docs:
                    doc.metadata["source"]=str(file_path)
                documents.extend(loaded_docs)
            elif suffix==".docx":
                docx=DocxDocument(str(file_path))
                text="\n".join(paragraph.text for paragraph in docx.paragraphs if paragraph.text.strip())
                if text.strip():
                    documents.append(Document(page_content=text,metadata={"source":str(file_path)}))
            elif suffix==".json":
                with open(file_path,"r",encoding="utf-8") as f:
                    data=json.load(f)
                documents.append(Document(page_content=json.dumps(data,indent=2,ensure_ascii=False),metadata={"source":str(file_path)}))
        except Exception as error:
            print(f"Error loading {file_path}: {error}")

    return documents





from src.document_loader import load_documents
from src.text_processor import split_documents
from src.vector_store import create_vector_store

def main():
    print("\nStarting Personal Knowledge Base Builder")

    # 1. Load documents

    print("\nStep 1: Loading documents...")

    documents = load_documents("data")

    print(f"Documents loaded: {len(documents)}")

    if not documents:
        print("No documents found. Add files inside data/.")
        return

    # 2. Split documents

    print("\nStep 2: Splitting documents...")

    chunks = split_documents(documents)

    print(f"Total chunks created: {len(chunks)}")

    # 3. Create vector database

    print("\nStep 3: Generating embeddings and FAISS index...")

    create_vector_store(chunks)

    print("\nKnowledge Base Built Successfully!")


if __name__ == "__main__":

    main()



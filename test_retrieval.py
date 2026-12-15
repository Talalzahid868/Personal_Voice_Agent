
from src.vector_store import load_vector_store


def main():

    print("Loading FAISS database...")

    vector_db = load_vector_store()

    question = input(
        "\nAsk something about yourself: "
    )

    print("\nSearching personal knowledge base...")

    results = vector_db.similarity_search(
        question,
        k=4
    )

    print("\nRetrieved Results:\n")

    for i, doc in enumerate(results, start=1):

        print(f"\n--- Result {i} ---")

        print("Source:", doc.metadata.get("source"))

        print("Content:", doc.page_content)


if __name__ == "__main__":

    main()




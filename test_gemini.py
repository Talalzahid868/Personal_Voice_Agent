
from src.llm import get_llm


def main():
    print("Connecting to Gemini...")

    try:
        llm = get_llm()

        response = llm.invoke(
            "Introduce yourself in one sentence."
        )

        print("\nGemini response:")
        print(response.content)

        print("\nGemini connection successful!")

    except Exception as error:
        print("\nGemini connection failed:")
        print(error)


if __name__ == "__main__":
    main()

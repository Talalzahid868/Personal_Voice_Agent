
from src.rag_chain import ask_question


question = "What is my favourite food?"

print("\nSending question to Personal AI Agent...")

result = ask_question(question)

print("\nAnswer:")
print(result["answer"])

print("\nRetrieved Sources:")

for source in result["sources"]:
    print(source)

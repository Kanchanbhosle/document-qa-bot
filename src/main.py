from query import generate_answer

print("\n" + "=" * 60)
print("📚 Document Q&A Bot")
print("=" * 60)

while True:

    question = input("\nAsk a question (or type exit): ")

    if question.lower() == "exit":
        break

    result = generate_answer(question)

    print("\n" + "=" * 60)
    print("ANSWER")
    print("=" * 60)

    print(result["answer"])

    print("\n" + "=" * 60)
    print("SOURCES")
    print("=" * 60)

    for source in result["sources"]:
        print("-", source)

    print("\n" + "=" * 60)
    print("RETRIEVED CHUNKS")
    print("=" * 60)

    for i, chunk in enumerate(result["chunks"], start=1):
        print(f"\nChunk {i}:\n")
        print(chunk[:500])
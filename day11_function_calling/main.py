
from ai.agent import ask_ai


def main():

    print("=" * 50)
    print("       AI CALCULATOR ASSISTANT")
    print("=" * 50)

    print("Ask any mathematical question.")
    print("Type 'exit' to close the application.")

    while True:

        question = input("\nYou: ").strip()

        if question.lower() == "exit":
            print("AI: Goodbye!")
            break

        if not question:
            print("Please enter a question.")
            continue

        try:

            answer = ask_ai(question)

            print("\nAI:", answer)

        except Exception as error:

            print("\nApplication Error:", error)


if __name__ == "__main__":
    main()

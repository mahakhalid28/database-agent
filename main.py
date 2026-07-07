from agent import query_database


def print_result(result):
    """Nicely print the raw data and explanation for one query."""
    print("\n Raw Data:")
    print(result["raw_data"])

    print("\n Explanation:")
    print(result["explanation"])


def main():
    print("=" * 60)
    print("DATABASE QUERY AGENT")
    print("=" * 60)
    print("Ask me anything about your database in plain English.")
    print("Type 'quit' or 'exit' to stop.\n")

    while True:
        user_question = input(" Your question: ").strip()

        # Let the user quit gracefully
        if user_question.lower() in ("quit", "exit"):
            print("Goodbye! ")
            break

        if not user_question:
            continue

        try:
            result = query_database(user_question)
            print_result(result)
        except Exception as e:
            print(f" Something went wrong: {e}")

        print("\n" + "-" * 60 + "\n")


if __name__ == "__main__":
    main()

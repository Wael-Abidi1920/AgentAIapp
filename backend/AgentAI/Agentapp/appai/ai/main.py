from graph import graph


if __name__ == "__main__":
    while True:
        user_input = input("\nYou: ")

        response = graph.invoke({
            "user_input": user_input
        })

        print("Agent:", response["result"])

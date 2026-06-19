from chatbot import chat_with_memory

print("=== AI Chatbot With Memory ===")
print("Type 'exit' to quit\n")

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    response = chat_with_memory(user_input)

    print("\nBot:", response)
    print()
    
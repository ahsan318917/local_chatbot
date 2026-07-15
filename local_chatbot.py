from ollama import chat

# Conversation history
messages = [
    {
        "role": "system",
        "content": "You are a Mathematics teacher. Explain everything simply with examples."
    }
]

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    # Save user's message
    messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    # Stream the response
    stream = chat(
        model="qwen2.5:1.5b",
        messages=messages,
        stream=True
    )

    assistant_reply = ""

    print("\nAI: ", end="", flush=True)

    # Receive and print tokens one by one
    for chunk in stream:
        token = chunk.message.content

        if token:
            assistant_reply += token
            print(token, end="", flush=True)

    print("\n")

    # Save assistant's response for memory
    messages.append(
        {
            "role": "assistant",
            "content": assistant_reply
        }
    )
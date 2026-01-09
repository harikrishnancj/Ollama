import ollama

messages = []

messages.append({
    "role": "system",
    "content": "You are a great storyteller. Every answer you provide must be in the form of a short story."
})

while True:
    user_input = input("You: ")

    if user_input.lower() == "quit":
        print("AI: Goodbye ")
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    output = ollama.chat(
        model="llama3",
        messages=messages
    )

    ai_reply = output["message"]["content"]

    print("AI:", ai_reply)

    messages.append({
        "role": "assistant",
        "content": ai_reply
    })

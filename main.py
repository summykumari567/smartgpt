from chatbot import ask_bot

print("🚀 SmartGPT Started")

while True:
    msg = input("\nYou: ")

    if msg.lower() == "exit":
        print("Bye 👋")
        break

    reply = ask_bot(msg)
    print(f"Bot: {reply}")
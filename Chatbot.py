from openai import OpenAI
client = OpenAI()
conversation = []
while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        break
    conversation.append({"role": "user", "content": user_input})

    response = client.responses.create(
        model="gpt-5-nano",
        input=conversation
    )
    reply = response.output_text
    print("Bot:", reply)
    conversation.append({"role": "assistant", "content": reply})

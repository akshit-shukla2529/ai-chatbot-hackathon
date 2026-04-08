from transformers import pipeline

print("AI Chatbot Started")

chatbot = pipeline("text-generation", model="gpt2")

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break
    response = chatbot(user_input, max_length=50)
    print("Bot:", response[0]['generated_text'])

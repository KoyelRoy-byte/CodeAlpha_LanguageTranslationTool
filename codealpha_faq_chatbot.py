faq = {
    "what is python": "Python is a programming language.",
    "what is ai": "AI stands for Artificial Intelligence.",
    "what is machine learning": "Machine Learning is a branch of AI.",
    "who created python": "Python was created by Guido van Rossum.",
    "what is data science": "Data Science is the process of analyzing data to gain insights."
}

print("=== FAQ Chatbot ===")

while True:
    question = input("You: ").lower()

    if question == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break

    elif question in faq:
        print("Bot:", faq[question])

    else:
        print("Bot: Sorry, I don't know the answer.")
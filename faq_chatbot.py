faq = {
    "what is python": "Python is a programming language.",
    "what is ai": "AI stands for Artificial Intelligence.",
    "what is machine learning": "Machine Learning is a branch of AI.",
    "who created python": "Python was created by Guido van Rossum."
}

question = input("Ask a question: ").lower()

if question in faq:
    print(faq[question])
else:
    print("Sorry, I don't know the answer.")
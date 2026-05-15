# # s = 'python code or anything'

# i = 1
# while i <= 10:
#     print(i)
#     i += 1
i = 1
fact = 1
while i <= 10:
    fact *= i
    print(fact)
    i += 1
print("Welcome to AI Chat Application")
print("Type 'bye' to exit")

while True:
    user = input("You: ").lower()

    if user == "hi":
        print("AI: Hello!")

    elif user == "hello":
        print("AI: Hi there! How can I help you?")

    elif user == "how are you":
        print("AI: I am fine, thank you!")

    elif user == "what is your name":
        print("AI: My name is Mini ChatGPT.")

    elif user == "what is python":
        print("AI: Python is a simple programming language.")

    elif user == "what is ai":
        print("AI: AI means Artificial Intelligence.")

    elif user == "who created you":
        print("AI: I was created using Python.")

    elif user == "bye":
        print("AI: Goodbye! Have a nice day.")
        break

    else:
        print("AI: Sorry, I don't understand.")
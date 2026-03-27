def chatbot():
    print("Simple chatbot (type 'Bye' for exit):")

while True:
    user=input("You :").lower()

    if user =="hello" or user=="hii":
        print("Hello!!,How can i help you?")
    elif user == "how are you":
        print("I M Fine,Thanks")
    elif user=="your name":
        print("I M simple rule-based chatbot")
    elif user=="bye":
        print("Good bye!,Have a nice day")
        break
    else:
        print("Sorry!,I can't understand")
chatbot()
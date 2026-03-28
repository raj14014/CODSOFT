def chatbot():
    print("Chatbot: Hello! I am your chatbot. Type 'bye' to exit.")

    while True:
        user = input("You: ")
        user = user.lower()

        # greetings
        if user == "hello" or user == "hi":
            print("Chatbot: Hello! How are you?")
        
        # how are you
        elif "how are you" in user:
            print("Chatbot: I am fine, thank you!")
        
        # name
        elif "your name" in user:
            print("Chatbot: My name is Simple Chatbot.")
        
        # time
        elif "time" in user:
            from datetime import datetime
            print("Chatbot: Current time is", datetime.now().strftime("%H:%M:%S"))
        
        # help
        elif "help" in user:
            print("Chatbot: You can ask me simple questions like hello, time, etc.")
        
        # exit
        elif user == "bye":
            print("Chatbot: Goodbye!")
            break
        
        # default answer
        else:
            print("Chatbot: Sorry, I don't understand.")

# run chatbot
chatbot()
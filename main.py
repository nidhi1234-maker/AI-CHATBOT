import random
import json

# Load intents
with open('intents.json') as file:
    data = json.load(file)

def chatbot():
    print("Chatbot is running... (type 'quit' to stop)")
    
    while True:
        user_input = input("You: ")
        
        if user_input.lower() == "quit":
            print("Chatbot: Goodbye!")
            break
        
        found = False
        
        for intent in data['intents']:
            for pattern in intent['patterns']:
                if pattern.lower() in user_input.lower():
                    print("Chatbot:", random.choice(intent['responses']))
                    found = True
                    break
        
        if not found:
            print("Chatbot: I don't understand.")

chatbot()
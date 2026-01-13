"""
Simple Rule-Based Chatbot in Python.
A basic keyword-matching bot for greetings and farewells.
"""

# Step 1: Define responses
responses = {
    "hello": "Hello! How can I assist you today?",
    "how are you?": "I'm just a bunch of code, but thanks for asking!",
    "what is your name?": "I am a simple rule-based chatbot.",
    "tell me a joke ": "Why did the computer go to the doctor? Because it had a virus!",
    "bye": "Goodbye! Have a great day!"
}
# Step 2: Create chatbot function
def chatbot(user_input):
    user_input = user_input.lower()
    for key in responses:
        if key in user_input:
            return responses[key]
    return "I'm sorry, I don't understand that. Try 'hello' or 'bye'"
# Step 3: Test chatbot
while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Chatbot: Goodbye!")
        break
    print("Chatbot:", chatbot(user_input))
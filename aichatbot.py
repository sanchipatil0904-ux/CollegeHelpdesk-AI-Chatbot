# College Helpdesk AI Chatbot (Python)
# Simple console-based chatbot using rule-based responses

import datetime

# FAQs database
faq = {
    "admission": "For admission details, visit the college admission office or website.",
    "fees": "You can pay fees online through the student portal or at the accounts office.",
    "library": "The library is open from 8 AM to 8 PM on weekdays.",
    "exam": "Exam schedules are available on the college notice board and website.",
    "hostel": "Hostel facilities are available for both boys and girls.",
    "placement": "The placement cell is located in Block B, Room 204.",
    "contact": "You can contact the helpdesk at helpdesk@college.edu",
}

print("===================================")
print("🎓 College Helpdesk AI Chatbot")
print("Type 'exit' to end the chat.")
print("===================================")

while True:
    user_input = input("\nYou: ").lower()

    # Exit condition
    if user_input == "exit":
        print("Bot: Thank you! Have a great day 😊")
        break

    # Greeting
    elif any(word in user_input for word in ["hello", "hi", "hey"]):
        print("Bot: Hello! How can I help you today?")

    # Time query
    elif "time" in user_input:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        print(f"Bot: Current time is {current_time}")

    # FAQ matching
    else:
        found = False
        for key in faq:
            if key in user_input:
                print(f"Bot: {faq[key]}")
                found = True
                break

        # Default response
        if not found:
            print("Bot: Sorry, I don't understand that. Please contact the college helpdesk.")

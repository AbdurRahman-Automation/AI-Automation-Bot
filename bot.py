# Simple AI-based Customer Support Bot
import time

def customer_bot(user_query):
    query = user_query.lower()
    
    print("\n[Bot]: Thinking...")
    time.sleep(1) # AI response delay simulation
    
    if "price" in query or "rate" in query:
        return "[Bot]: Our AI Automation services start from $20/hour. Custom bots start from $150."
    elif "services" in query or "work" in query:
        return "[Bot]: We provide AI Chatbots, Web Scraping, and Workflow Automation solutions."
    elif "contact" in query or "email" in query:
        return "[Bot]: You can contact us at khan761015az@gmail.com."
    else:
        return "[Bot]: Thank you for your message! Our team will get back to you shortly."

# Test the bot
print("--- AI Customer Support Bot Active ---")
user_input = input("Ask the bot something (e.g., price, services, contact): ")
response = customer_bot(user_input)
print(response)

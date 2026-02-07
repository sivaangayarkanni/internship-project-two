import re
from difflib import get_close_matches

class CustomerServiceChatbot:
    def __init__(self):
        self.knowledge_base = {
            "greeting": {
                "patterns": ["hello", "hi", "hey", "good morning", "good afternoon"],
                "responses": ["Hello! How can I help you today?", "Hi there! What can I assist you with?"]
            },
            "hours": {
                "patterns": ["hours", "open", "close", "timing", "schedule"],
                "responses": ["We're open Monday-Friday 9AM-6PM, and Saturday 10AM-4PM."]
            },
            "shipping": {
                "patterns": ["shipping", "delivery", "ship", "deliver", "tracking"],
                "responses": ["Standard shipping takes 3-5 business days. Express shipping is 1-2 days. You can track your order using the tracking number sent to your email."]
            },
            "return": {
                "patterns": ["return", "refund", "exchange", "money back"],
                "responses": ["You can return items within 30 days of purchase. Visit our returns portal or contact support@company.com for assistance."]
            },
            "payment": {
                "patterns": ["payment", "pay", "credit card", "debit", "paypal"],
                "responses": ["We accept all major credit cards, debit cards, and PayPal. All transactions are secure and encrypted."]
            },
            "contact": {
                "patterns": ["contact", "phone", "email", "support", "help"],
                "responses": ["You can reach us at support@company.com or call 1-800-123-4567. Our support team is available during business hours."]
            },
            "goodbye": {
                "patterns": ["bye", "goodbye", "thanks", "thank you", "exit"],
                "responses": ["You're welcome! Have a great day!", "Goodbye! Feel free to reach out anytime."]
            }
        }
    
    def preprocess(self, text):
        return re.sub(r'[^\w\s]', '', text.lower().strip())
    
    def get_response(self, user_input):
        processed = self.preprocess(user_input)
        words = processed.split()
        
        for category, data in self.knowledge_base.items():
            for word in words:
                if word in data["patterns"] or get_close_matches(word, data["patterns"], n=1, cutoff=0.8):
                    return data["responses"][0]
        
        return "I'm not sure I understand. Could you rephrase that? Or contact our support team at support@company.com for more help."
    
    def chat(self):
        print("Chatbot: Hello! I'm your customer service assistant. How can I help you today?")
        print("(Type 'quit' to exit)\n")
        
        while True:
            user_input = input("You: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("Chatbot: Goodbye! Have a great day!")
                break
            
            if not user_input:
                continue
            
            response = self.get_response(user_input)
            print(f"Chatbot: {response}\n")

if __name__ == "__main__":
    bot = CustomerServiceChatbot()
    bot.chat()

# chatbot.py
import openai
import os
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

def format_news_with_ai(news_text, topic="general"):
    today = datetime.now().strftime("%B %d, %Y")
    prompt = f"""
You are a helpful, friendly AI assistant that summarizes news for users in a conversational tone.

Today's date is {today}.
The user asked for the latest news about "{topic}". Here are the headlines:

{news_text}

Summarize the top stories in a natural, short conversation. Mention 2–3 of the most important items.
"""

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7
        )
        return response['choices'][0]['message']['content']
    except Exception as e:
        return f"Error generating response: {e}"

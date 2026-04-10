# openai_agent.py
!pip install crewai openai
from openai import OpenAI
import os

api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI()

# ----------- FUNCTIONS -----------

def generate_quiz(topic):
    return f"Quiz on {topic}:\n1. What is {topic}?\n2. Explain its uses."

def summarize_text(text):
    return f"Summary: {text[:60]}..."

# ----------- SIMPLE AGENT -----------

def study_assistant(query):
    if "quiz" in query.lower():
        return generate_quiz(query)
    elif "summary" in query.lower():
        return summarize_text(query)
    else:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": query}]
        )
        return response.choices[0].message.content

# ----------- RUN -----------

if __name__ == "__main__":
    print("AI Study Assistant (type 'exit' to stop)\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            break

        answer = study_assistant(user_input)
        print("AI:", answer)

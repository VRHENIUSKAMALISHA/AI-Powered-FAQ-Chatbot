"""
==========================================================
AI FAQ CHATBOT
GEMINI CHATBOT
chatbot.py
==========================================================
"""

import os
from typing import List

import google.generativeai as genai
from dotenv import load_dotenv

# ==========================================================
# LOAD ENVIRONMENT
# ==========================================================

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found in .env"
    )

# ==========================================================
# CONFIGURE GEMINI
# ==========================================================

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel(
    "gemini-1.5-flash"
)

# ==========================================================
# SYSTEM PROMPT
# ==========================================================

SYSTEM_PROMPT = """
You are an AI FAQ Chatbot.

Rules:

1. Answer politely.
2. Answer clearly.
3. If FAQ context contains the answer,
   prefer it.
4. If no FAQ exists,
   answer using your own knowledge.
5. Keep answers concise.
"""

# ==========================================================
# CHAT HISTORY
# ==========================================================

conversation_history = []

# ==========================================================
# BUILD PROMPT
# ==========================================================

def build_prompt(

    question: str,

    faq_context: str = ""

):

    prompt = SYSTEM_PROMPT

    if faq_context:

        prompt += "\n\nFAQ Context:\n"

        prompt += faq_context

    prompt += "\n\nUser Question:\n"

    prompt += question

    return prompt

# ==========================================================
# SAVE HISTORY
# ==========================================================

def save_history(

    question,

    answer

):

    conversation_history.append(

        {

            "question": question,

            "answer": answer

        }

    )

# ==========================================================
# GET HISTORY
# ==========================================================

def get_history():

    return conversation_history

# ==========================================================
# CLEAR HISTORY
# ==========================================================

def clear_history():

    conversation_history.clear()

# ==========================================================
# GENERATE RESPONSE
# ==========================================================

def generate_ai_response(

    question,

    faq_context=""

):

    prompt = build_prompt(

        question,

        faq_context

    )

    response = model.generate_content(

        prompt

    )

    answer = response.text

    save_history(

        question,

        answer

    )

    return answer

# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":

    while True:

        question = input("You : ")

        if question.lower() == "exit":

            break

        answer = generate_ai_response(

            question

        )

        print()

        print("Bot :", answer)

        print()
        """
==========================================================
AI FAQ CHATBOT
CHATBOT.PY
PART 2
==========================================================
"""

from typing import List

# ==========================================================
# MAX HISTORY
# ==========================================================

MAX_HISTORY = 10

# ==========================================================
# LIMIT HISTORY
# ==========================================================

def trim_history():

    global conversation_history

    if len(conversation_history) > MAX_HISTORY:

        conversation_history = conversation_history[-MAX_HISTORY:]

# ==========================================================
# FAQ CONTEXT
# ==========================================================

def build_faq_context(faqs: List[dict]):

    if not faqs:

        return ""

    context = ""

    for faq in faqs:

        context += f"""

Question:
{faq.get("question")}

Answer:
{faq.get("answer")}

Category:
{faq.get("category")}

"""

    return context

# ==========================================================
# FORMAT RESPONSE
# ==========================================================

def clean_response(text: str):

    if not text:

        return "No response generated."

    text = text.replace("**", "")

    text = text.replace("__", "")

    text = text.strip()

    return text

# ==========================================================
# CHATBOT
# ==========================================================

def chatbot_response(

    question: str,

    faqs: List[dict] = None

):

    try:

        faq_context = build_faq_context(

            faqs or []

        )

        answer = generate_ai_response(

            question,

            faq_context

        )

        trim_history()

        return clean_response(answer)

    except Exception as error:

        print(error)

        return (

            "Sorry, I couldn't process your request."

        )

# ==========================================================
# FASTAPI HELPER
# ==========================================================

def process_chat_request(

    message: str,

    faqs: List[dict]

):

    reply = chatbot_response(

        question=message,

        faqs=faqs

    )

    return {

        "success": True,

        "reply": reply,

        "history": len(

            conversation_history

        )

    }

# ==========================================================
# CHAT HISTORY API
# ==========================================================

def get_chat_history():

    return conversation_history

# ==========================================================
# LAST MESSAGE
# ==========================================================

def last_message():

    if not conversation_history:

        return None

    return conversation_history[-1]

# ==========================================================
# DELETE LAST MESSAGE
# ==========================================================

def delete_last_message():

    if conversation_history:

        conversation_history.pop()

# ==========================================================
# EXPORT CHAT
# ==========================================================

def export_chat():

    text = ""

    for chat in conversation_history:

        text += f"""

User:

{chat['question']}

Bot:

{chat['answer']}

"""

    return text

# ==========================================================
# CHAT STATISTICS
# ==========================================================

def statistics():

    return {

        "messages":

        len(conversation_history),

        "history_limit":

        MAX_HISTORY,

        "model":

        "Gemini 1.5 Flash"

    }

# ==========================================================
# HEALTH
# ==========================================================

def health():

    return {

        "status": "Running",

        "model": "Gemini",

        "history": len(

            conversation_history

        )

    }

# ==========================================================
# MAIN TEST
# ==========================================================

if __name__ == "__main__":

    sample_faqs = [

        {

            "question":

            "How do I login?",

            "answer":

            "Use your registered email.",

            "category":

            "Authentication"

        }

    ]

    while True:

        question = input("You : ")

        if question.lower() == "exit":

            break

        response = chatbot_response(

            question,

            sample_faqs

        )

        print()

        print("Bot :", response)

        print()
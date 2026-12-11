import os, json
from groq import Groq

_client = None

def get_client():
    global _client
    if _client is None:
        _client = Groq(api_key=os.getenv("GROQ_API_KEY"))
    return _client

def call_groq(prompt, system="You are a helpful study assistant. Always return valid JSON."):
    res = get_client().chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )
    text = res.choices[0].message.content.strip()
    try:
        if "```" in text:
            text = text.split("```")[1].replace("json", "").strip()
        return json.loads(text)
    except:
        return {"raw_text": text}

def generate_quiz_with_groq(topic, num_questions=5):
    prompt = f"""
    Generate {num_questions} MCQs on topic: {topic}
    Return ONLY JSON in this format:
    {{"quiz": [{{"question": "...", "options": ["A","B","C","D"], "correct_answer": "A"}}]}}
    """
    return call_groq(prompt)

def generate_flashcards_with_groq(topic, count=10):
    prompt = f"""
    Generate {count} flashcards on {topic}
    Return ONLY JSON: {{"flashcards": [{{"front": "...", "back": "..."}}]}}
    """
    return call_groq(prompt)

def generate_summary_with_groq(text):
    prompt = f"Summarize this study material in simple points, with key points and exam tips. Text: {text[:4000]}"
    return call_groq(prompt)
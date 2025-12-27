import os
from openai import OpenAI

# API key environment se uthao
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise RuntimeError("OPENAI_API_KEY environment variable set nahi hai")

client = OpenAI(api_key=api_key)

def generate_clickbait(prompt, category):
    system_msg = f"""
    You are a viral YouTube title expert.
    Generate a highly clickbait, emotional, curiosity-driven YouTube title.
    Category: {category}
    Use emojis and power words.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_msg},
            {"role": "user", "content": prompt}
        ],
        temperature=0.9,
        max_tokens=40
    )

    return response.choices[0].message.content

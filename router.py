import google.generativeai as genai
import os
import json
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
llm = genai.GenerativeModel("gemini-2.5-flash")


def decide_mode(question):

    prompt = f"""
You are an AI router.

Decide mode:
- rag
- mcp
- both

Return ONLY valid JSON like:
{{"mode":"rag"}}

Question:
{question}
"""

    res = llm.generate_content(prompt).text

    try:
        # extract JSON safely
        start = res.find("{")
        end = res.rfind("}") + 1
        clean_json = json.loads(res[start:end])
        return clean_json["mode"]

    except:
        return "rag"
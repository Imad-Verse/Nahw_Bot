import traceback
from groq import Groq
from config import GROQ_API_KEY
from utils.logger import logger

# Initialize Groq client
client = Groq(api_key=GROQ_API_KEY)

async def ask_ai(prompt_text: str, system_instruction: str = "") -> str:
    """
    Sends a prompt to the Groq API and returns the response.
    """
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": system_instruction 
                },
                {
                    "role": "user",
                    "content": prompt_text,
                }
            ],
            model="llama-3.3-70b-versatile",
            temperature=0.3,
            max_tokens=4000,
            timeout=30,
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        error_details = traceback.format_exc()
        logger.error(f"Groq Error Details:\n{error_details}")
        return "⚠️ عذراً، واجهت مشكلة تقنية في الاتصال بالخادم. يرجى المحاولة لاحقاً."

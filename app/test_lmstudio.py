# app/app/services/openai_service.py
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY", "lm-studio"),
    base_url=os.getenv("OPENAI_BASE_URL", None)  # 없으면 OpenAI 공식 API
)

def chat(user_input: str) -> str:
    resp = client.chat.completions.create(
        model=os.getenv("MODEL_NAME", "lmstudio-model"),
        messages=[
            {"role":"system","content":"너는 여행 큐레이터다."},
            {"role":"user","content": user_input},
        ],
    )
    return resp.choices[0].message.content

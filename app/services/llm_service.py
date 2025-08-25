# app/services/llm_service.py
import os
from openai import OpenAI

# LM Studio는 OpenAI 호환 서버를 제공하므로 base_url만 바꿔주면 됩니다.
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY", "lm-studio"),  # LM Studio는 아무 값이어도 됨
    base_url=os.getenv("OPENAI_BASE_URL", "http://localhost:1234/v1")  # LM Studio 기본 URL
)

def chat(user_input: str) -> str:
    resp = client.chat.completions.create(
        model=os.getenv("MODEL_NAME", "lmstudio-model"),  # LM Studio에서 선택한 모델 이름
        messages=[
            {"role": "system", "content": "너는 충북 지역 축제 큐레이터다."},
            {"role": "user", "content": user_input},
        ],
    )
    return resp.choices[0].message.content

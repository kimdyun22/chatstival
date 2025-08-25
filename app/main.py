### chat gpt (open ai 정식) api 사용시 ###

# import os
# # 런타임에서도 안전하게 UTF-8 보정
# os.environ.setdefault("PYTHONUTF8", "1")
# os.environ.setdefault("PYTHONIOENCODING", "UTF-8")
# os.environ.setdefault("LANG", "C.UTF-8")
# os.environ.setdefault("LC_ALL", "C.UTF-8")

# from fastapi import FastAPI, Body, HTTPException
# from fastapi.responses import JSONResponse
# from pydantic_settings import BaseSettings
# from typing import Optional
# from openai import OpenAI

# class Settings(BaseSettings):
#     OPENAI_API_KEY: Optional[str] = None
#     MODEL_NAME: str = "gpt-4o-mini"

# settings = Settings()
# client = OpenAI(api_key=settings.OPENAI_API_KEY) if settings.OPENAI_API_KEY else None

# app = FastAPI(title="Chatstival API (clean start)")

# @app.get("/health")
# def health():
#     return {"ok": True, "openai_configured": bool(client), "model": settings.MODEL_NAME}

# # 디버그용: 한글 포함 바디가 문제 없는지 확인
# @app.post("/echo")
# def echo(payload: dict = Body(...)):
#     return {"you_sent": payload}

# # 최소 /chat: OpenAI 미설정이면 400으로 친절히 응답
# @app.post("/chat")
# def chat(user_input: str = Body(..., embed=True)):
#     if not client:
#         return JSONResponse(status_code=400, content={"error": "OPENAI_API_KEY가 설정되지 않았습니다(.env 확인)."})
#     try:
#         # 인코딩 이슈 회피를 위해 단일 문자열 입력 사용
#         prompt = f"너는 Chatstival 여행 큐레이터다. 간결한 한국어로 답하라.\n\n사용자: {user_input}"
#         resp = client.responses.create(model=settings.MODEL_NAME, input=prompt)
#         text = getattr(resp, "output_text", None) or "(빈 응답)"
#         return {"messages": [{"role": "assistant", "content": text}], "response_id": resp.id}
#     except Exception as e:
#         import traceback; traceback.print_exc()
#         raise HTTPException(status_code=502, detail="OpenAI 호출 실패: 서버 로그 확인")

### lm studio(open ai 호환) 모델 사용시
from fastapi import FastAPI
from app.services.llm_service import chat
from pydantic import BaseModel
from fastapi.responses import JSONResponse

app = FastAPI()

class ChatRequest(BaseModel):
    user_input: str

@app.post("/chat/")
def chat_endpoint(req: ChatRequest):
    answer = chat(req.user_input)
    return JSONResponse(content={"answer": answer}, media_type="application/json; charset=utf-8")

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 개발 단계에서는 전체 허용
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

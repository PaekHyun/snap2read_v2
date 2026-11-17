"""snap2read 설정 파일 예시 — 이 파일을 config.py로 복사해서 사용하세요.

⚠️ config.py는 .gitignore에 등록돼 있어 GitHub에 올라가지 않습니다 (API 키 보호).
   다른 PC에서는 이 파일을 config.py로 복사한 뒤 키를 넣으세요.

## API 키 발급 (둘 다 무료, 카드 불필요)
- Gemini: https://aistudio.google.com → "Get API key" → 키 복사
- Groq:   https://console.groq.com → "API Keys" → Create API Key
"""

GEMINI_API_KEY = ""     # 여기에 Gemini 키 붙여넣기
GROQ_API_KEY = ""       # 여기에 Groq 키 붙여넣기

GEMINI_MODEL = "gemini-3.1-flash-lite"    # 2026-11 기준 (3.8-flash는 부하 잦음, 2.5는 신규 중단)
GROQ_MODEL = "openai/gpt-oss-120b"   # 무료 티어 (2026-11 기준: llama 계열은 유료 전환됨)

LLM_ENGINE = ""    # "free" | "ollama" | "" (시작 시 선택 프롬프트)

# 번역체 — 양쪽 엔진(Ollama + Free API)에 동일 적용. 자유롭게 수정하세요.
# {target}은 언어 선택에 따라 자동 치환 (예: "한국어", "영어")
TRANSLATE_STYLE = (
    "다음 텍스트를 {target}로 번역하세요. "
    "규칙: 아동 도서 번역체로 자연스럽게. 인물을 지칭할 때는 그, 그녀 대신 이름을 "
    "사용해도 자연스러우면 이름으로. 번역문만 출력하고 설명은 출력하지 마세요."
)

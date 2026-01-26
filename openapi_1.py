"""
OPEN_API_KEY 테스트
.env에서 API 키를 가져와서 작동하는지 여부 확인
"""
import os
from dotenv import load_dotenv
from openai import OpenAI

print("=" * 60)
print("openai테스트 시작")
print("=" * 60)

# 1. .env 로드
print("\n .env 파일 로드 중 .....")
load_dotenv()

# 2. API 키 확인
api_key = os.getenv("OPEN_API_KEY")
EXCHANGE_RATE_KEY = os.getenv("EXCHANGE_RATE_KEY")

if not api_key :
    print("실패 : OPEN_API_KEY 찾을수 없습니다")
    print(".env 파일에 OPEN_API_KEY 설정되어 있는지 확인하세요")
    exit()


# 3. openai 클라이언트 생성
print("\n openai 클라이언트 생성 중...")
try :
    client = OpenAI(api_key = api_key) 
    print("\n openai 클라이언트 성공")
except Exception as e :
    print("클라이언트 생성 실패")
    exit()

# 4. 사용자 정보 입력
print("\n" + "🔮 AI 사주 서비스에 오신 것을 환영합니다 🔮")
name = input("이름을 입력하세요: ")
age = input("나이를 입력하세요: ")

print(f"\n{name}님({age}세)의 기운을 분석하는 중입니다...")

# 5. 사주 분석 요청
try:
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {
                "role": "system", 
                "content": "너는 명리학과 사주에 정통한 노련한 역술가야. 사용자의 이름과 나이를 바탕으로 오늘의 운세, 성격, 조언을 친절하고 신비로운 말투로 알려줘. 가급적 전문 용어를 섞어서 신뢰감을 주되 이해하기 쉽게 설명해줘."
            },
            {
                "role": "user", 
                "content": f"이름은 {name}이고 나이는 {age}세입니다. 저의 사주와 운세를 봐주세요."
            }
        ],
        temperature=0.7
    )

    # 결과 출력
    saju_result = response.choices[0].message.content
    print("\n" + "=" * 60)
    print(f"✨ {name} 님의 사주 분석 결과 ✨")
    print("-" * 60)
    print(saju_result)
    print("=" * 60)

except Exception as e:
    print(f"사주 분석 중 오류 발생: {e}")
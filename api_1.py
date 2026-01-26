import requests 
import os
from dotenv  import load_dotenv

#1.  환경 변수 로드
load_dotenv()
API_KEY = os.getenv("EXCHANGE_RATE_KEY")

def get_global_exchange_rate() :
    # 2. exchangerate-api 전용 주소
    url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/USD"

    # 3. api 응답 결과 성공 인지 확인
    try :
        response = requests.get(url)
        data = response.json()

        if data["result"] == "success"  :
            rate = data["conversion_rates"]["KRW"]  # 필요한 데이터만 추출
            last_update=data['time_last_update_utc'] #마지막 업데이 시간
            return  rate, last_update
        else :
            # 오류메시지
            print(f"❌ API오류 : {data.get('error-type')}")
            return None, None

    except Exception as e:
        # 시스템오류
        print(f"❌시스템오류{e}")
        return None, None


rate , update_time = get_global_exchange_rate()
print("=" * 40)
print(f"🌍 글로벌 실시간 환율 정보 (출처: ExchangeRate-API)")
print(f"📅 데이터 업데이트 시각(UTC): {update_time}")
print(f"💰 현재 1달러($)당 환율: {rate:,.2f}원")
print("-" * 40) 

# 1000달러 수입시 수입총원가 

usd_price = 1000
total_cost = (usd_price * rate)*1.1
print(f"{usd_price:,}달러 물품 수입 총 원가 : {total_cost:,.0f}원")
print("="*60)
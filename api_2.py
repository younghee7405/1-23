import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("EXCHANGE_RATE_KEY")

# response = requests.get(url)
# df = response.json()
# print(df)

def currency_invoice(price_dict):
    url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/USD"
    df = requests.get(url).json()['conversion_rates']

    print("\n"+"-"*70)
    print("🚢 실시간 API연동 수입 견적 리포트")
    print("-"*70)
    
    for  item , (price, unit)   in   price_dict.items() :
        # 외화가격     * 한국 환율 = 원화가격   100
        # (외화가격/해당국가환율) *한국 환율
        items_krw = (price/df[unit])*df["KRW"]
        print(f"{item:<8}|{price:>10}{unit}=>{items_krw:>12,.2f}원")

    

# 샘풀 데이터 
sample_items ={
    "미국 사과" : (100,"USD"),
    "일본 자동차" : (100000, "JPY"),
    "유럽 가방" : (300,"EUR")
}

currency_invoice(sample_items)
import os
import requests
import tkinter as tk
from tkinter import messagebox
from dotenv import load_dotenv

# .env 파일 로드
load_dotenv()
API_KEY = os.getenv("ㅍ")

class PurpleExchangeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Purple Exchange")
        self.root.geometry("400x550")
        self.root.configure(bg="#f3f0ff")  # 아주 연한 보라색 배경

        # 테마 색상 설정
        self.primary_purple = "#6c5ce7"
        self.dark_purple = "#4834d4"
        self.text_color = "#2d3436"

        # 1. 헤더
        tk.Label(root, text="보라 환율 계산기", font=("Pretendard", 22, "bold"), 
                 bg="#f3f0ff", fg=self.dark_purple, pady=20).pack()

        # 2. 금액 입력 섹션
        input_frame = tk.Frame(root, bg="#f3f0ff")
        input_frame.pack(pady=10)

        tk.Label(input_frame, text="한화 금액 (KRW)", font=("Pretendard", 10), 
                 bg="#f3f0ff", fg="#636e72").pack(anchor="w")
        self.amount_entry = tk.Entry(input_frame, font=("Pretendard", 14), width=25, 
                                     bd=2, relief="flat", highlightthickness=1, 
                                     highlightbackground="#dee2e6", highlightcolor=self.primary_purple)
        self.amount_entry.insert(0, "100000")
        self.amount_entry.pack(pady=5)

        # 3. 수수료 슬라이더 섹션
        fee_frame = tk.Frame(root, bg="#f3f0ff")
        fee_frame.pack(pady=10)

        self.fee_label = tk.Label(fee_frame, text="수수료 설정: 0.7%", font=("Pretendard", 10), 
                                  bg="#f3f0ff", fg=self.primary_purple, font=("Pretendard", 10, "bold"))
        self.fee_label.pack(anchor="w")

        self.fee_slider = tk.Scale(fee_frame, from_=0.0, to=1.5, resolution=0.1, 
                                   orient="horizontal", length=280, bg="#f3f0ff", 
                                   highlightthickness=0, troughcolor="#dcdde1", 
                                   activebackground=self.primary_purple, 
                                   command=self.update_fee_label)
        self.fee_slider.set(0.7)
        self.fee_slider.pack()

        # 4. 계산 버튼
        self.calc_button = tk.Button(root, text="실시간 환전하기", font=("Pretendard", 13, "bold"), 
                                     bg=self.primary_purple, fg="white", width=20, height=2, 
                                     relief="flat", cursor="hand2", command=self.calculate)
        self.calc_button.pack(pady=30)

        # 5. 결과 표시 섹션
        self.result_frame = tk.Frame(root, bg="white", padx=20, pady=20, highlightthickness=1, 
                                     highlightbackground="#efebff")
        
        self.base_rate_label = tk.Label(self.result_frame, text="기준 환율: -", bg="white", fg="#b2bec3", font=("Pretendard", 9))
        self.base_rate_label.pack()

        self.usd_result_label = tk.Label(self.result_frame, text="$ 0.00", bg="white", 
                                         fg=self.primary_purple, font=("Pretendard", 24, "bold"))
        self.usd_result_label.pack(pady=5)

        self.eff_rate_label = tk.Label(self.result_frame, text="수수료 반영 환율 적용", bg="white", 
                                       fg="#b2bec3", font=("Pretendard", 9))
        self.eff_rate_label.pack()

    def update_fee_label(self, val):
        self.fee_label.config(text=f"수수료 설정: {val}%")

    def get_usd_rate(self):
        url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/KRW"
        try:
            response = requests.get(url, timeout=5)
            data = response.json()
            if data.get("result") == "success":
                return data["conversion_rates"]["USD"]
        except Exception as e:
            messagebox.showerror("오류", f"환율 정보를 가져오지 못했습니다.\n{e}")
        return None

    def calculate(self):
        # 결과 창 보여주기
        self.result_frame.pack(fill="x", padx=40)
        
        try:
            krw_amount = float(self.amount_entry.get())
            fee_percent = float(self.fee_slider.get())
            
            base_rate = self.get_usd_rate()
            if base_rate:
                effective_rate = base_rate * (1 - (fee_percent / 100))
                final_usd = krw_amount * effective_rate
                
                self.base_rate_label.config(text=f"기준 환율: 1 KRW = {base_rate:.6f} USD")
                self.usd_result_label.config(text=f"$ {final_usd:,.2f}")
                self.eff_rate_label.config(text=f"실질 환율: {effective_rate:.6f} USD")
        except ValueError:
            messagebox.showwarning("입력 오류", "금액을 숫자로 입력해주세요.")

if __name__ == "__main__":
    root = tk.Tk()
    app = PurpleExchangeApp(root)
    root.mainloop()
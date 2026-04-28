from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    print("Hata: API anahtarı bulunamadı.")

else:
    print(f"Anahtar başarıyla yüklendi.{api_key[5:]}...***")

    client = OpenAI (api_key=api_key)

    print("OPENAI' a Merhaba deniliyor...")

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "Sen motive edici bir asistansın."},
                {"role": "system","content":"Yazılımcılara motive edici, kısa bir mesaj yaz."}
            ]
        )

        print("-" * 50)
        print(f"AI Cevabı: \n{response.choices[0].message.content}")
        print("-" * 50)
    except Exception as e:
        print(f"Hata oluştu: {e}")

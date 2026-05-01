import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

cevap = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {
            "role": "user",
            "content": "Merhaba! Türkçe cevap ver. Veri analizinde en önemli 3 adım nedir?"
        }
    ]
)

print("✅ API bağlantısı başarılı!")
print("\n📝 Cevap:")
print(cevap.choices[0].message.content)
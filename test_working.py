# test_working.py
"""
Рабочий тест генерации текста
"""
import requests
import json

def test_generation():
    print("🧪 Тестируем генерацию текста...")
    
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3.2:1b",
                "prompt": "Say hello in Russian",
                "stream": False
            },
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            print("✅ УСПЕХ! Модель работает!")
            print("📝 Ответ:", result.get("response", "No response"))
        else:
            print("❌ Ошибка HTTP:", response.status_code)
            print("Текст ошибки:", response.text)
            
    except Exception as e:
        print("❌ Ошибка:", str(e))

if __name__ == "__main__":
    test_generation()
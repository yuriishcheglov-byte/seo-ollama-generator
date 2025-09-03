# simple_test.py
"""
Простой тест работы модели
"""
import requests

def simple_test():
    print("🧪 Простой тест модели...")
    
    try:
        # Очень простой запрос
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "phi3:mini",
                "prompt": "Hello, say hi in Russian",
                "stream": False
            },
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Модель работает!")
            print("📝 Ответ:", result.get("response", "No response"))
        else:
            print("❌ Ошибка HTTP:", response.status_code)
            
    except Exception as e:
        print("❌ Ошибка:", str(e))

if __name__ == "__main__":
    simple_test()
# test_ollama.py
"""
Тестирование работы Ollama
"""
from ollama_service import ollama

def download_model():
    """Скачать модель если не скачана"""
    try:
        response = requests.get("http://localhost:11434/api/tags")
        models = response.json().get("models", [])
        model_names = [model["name"] for model in models]
        
        if "llama3.2:1b" not in model_names:
            print("📥 Скачиваем модель llama3.2:1b...")
            import subprocess
            result = subprocess.run(["ollama", "pull", "llama3.2:1b"], 
                                  capture_output=True, text=True)
            if result.returncode == 0:
                print("✅ Модель скачана успешно")
            else:
                print("❌ Ошибка скачивания:", result.stderr)
        else:
            print("✅ Модель уже установлена")
            
    except requests.exceptions.ConnectionError:
        print("❌ Ollama не запущен. Запустите: ollama serve")

def test_ollama():
    """Протестировать работу Ollama"""
    print("🧪 Тестируем Ollama...")
    
    # Тестовый промпт
    test_prompt = "Напиши приветствие на русском языке длиной 1-2 предложения."
    
    result = ollama.generate_text(test_prompt)
    
    if result:
        print("✅ Ollama работает!")
        print("📝 Ответ:", result)
    else:
        print("❌ Ollama не отвечает")

if __name__ == "__main__":
    download_model()
    test_ollama()
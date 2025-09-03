# ollama_service.py
"""
Сервис для работы с локальной моделью через Ollama
"""
import json
import requests
from typing import Dict, Any

class OllamaService:
    def __init__(self, model_name: str = "phi3:mini"):
        self.base_url = "http://localhost:11434"
        self.model_name = model_name
    
    def generate_text(self, prompt: str, json_mode: bool = False) -> str:
        """Генерация текста через Ollama API"""
        payload = {
            "model": self.model_name,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.3,
                "top_p": 0.9
            }
        }
        
        if json_mode:
            payload["format"] = "json"
        
        try:
            response = requests.post(
                f"{self.base_url}/api/generate",
                json=payload,
                timeout=120
            )
            response.raise_for_status()
            result = response.json()
            return result["response"]
        except requests.exceptions.ConnectionError:
            raise Exception("Ollama не запущен. Запустите: ollama serve")
        except Exception as e:
            raise Exception(f"Ошибка генерации: {str(e)}")
    
    def generate_structured(self, prompt: str, schema: Dict[str, Any]) -> Dict[str, Any]:
        """Генерация структурированных данных (заглушка пока)"""
        # Пока будем использовать обычную генерацию
        response = self.generate_text(prompt)
        return {"title": "Заголовок", "outline": [{"heading": "Раздел 1", "notes": "Заметки"}]}

# Глобальный экземпляр сервиса
ollama = OllamaService()
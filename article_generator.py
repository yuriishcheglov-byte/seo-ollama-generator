# article_generator.py
"""
Генератор статей с использованием локальной модели
"""
import json
import requests
from typing import Dict, Any

class ArticleGenerator:
    def __init__(self, model_name: str = "llama3.2:1b"):
        self.model_name = model_name
        self.base_url = "http://localhost:11434/api/generate"
    
    def generate_outline(self, topic: str) -> str:
        """Генерация плана статьи"""
        prompt = f"""Создай план статьи на тему: {topic}
Верни только план в виде маркированного списка на русском.
Тема: {topic}
"""
        
        response = requests.post(
            self.base_url,
            json={
                "model": self.model_name,
                "prompt": prompt,
                "stream": False
            },
            timeout=60
        )
        
        if response.status_code == 200:
            return response.json()["response"]
        return "Не удалось сгенерировать план"
    
    def generate_section(self, section_title: str) -> str:
        """Генерация раздела статьи"""
        prompt = f"""Напиши раздел статьи на русском языке.
Заголовок: {section_title}
Напиши 2-3 абзаца текста.
"""
        
        response = requests.post(
            self.base_url,
            json={
                "model": self.model_name,
                "prompt": prompt,
                "stream": False
            },
            timeout=60
        )
        
        if response.status_code == 200:
            return response.json()["response"]
        return "Не удалось сгенерировать раздел"

def main():
    """Основная функция"""
    print("📝 Генератор статей запущен!")
    generator = ArticleGenerator()
    
    # Тестовая тема
    topic = "SEO для начинающих"
    
    print(f"🧩 Генерируем план для темы: {topic}")
    outline = generator.generate_outline(topic)
    print("📋 План статьи:")
    print(outline)
    
    # Генерация первого раздела
    print("\n📄 Генерируем первый раздел...")
    first_section = generator.generate_section("Что такое SEO")
    print("📝 Первый раздел:")
    print(first_section)

if __name__ == "__main__":
    main()
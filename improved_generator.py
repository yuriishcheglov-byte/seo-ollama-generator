# improved_generator.py
"""
Улучшенный генератор статей с сохранением в файл
"""
import json
from datetime import datetime
from article_generator import ArticleGenerator

class ImprovedArticleGenerator(ArticleGenerator):
    def __init__(self, model_name: str = "llama3.2:1b"):
        super().__init__(model_name)
    
    def generate_complete_article(self, topic: str, output_file: str = None):
        """Генерация полной статьи"""
        print(f"📝 Начинаем генерацию статьи: {topic}")
        
        # Генерация плана
        print("🧩 Генерируем план...")
        outline = self.generate_outline(topic)
        
        # Генерация содержания
        print("📄 Генерируем содержание...")
        content = self.generate_section("Введение в " + topic)
        
        # Сохранение результата
        article = {
            "topic": topic,
            "generated_at": datetime.now().isoformat(),
            "outline": outline,
            "content": content,
            "model": self.model_name
        }
        
        if output_file:
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(article, f, indent=2, ensure_ascii=False)
            print(f"💾 Статья сохранена в: {output_file}")
        
        return article

def main():
    generator = ImprovedArticleGenerator()
    
    # Генерация статьи
    topic = "Основы SEO для новичков"
    article = generator.generate_complete_article(
        topic, 
        output_file="my_first_article.json"
    )
    
    print("\n🎉 Статья готова!")
    print(f"Тема: {article['topic']}")
    print(f"Модель: {article['model']}")
    print("\n📋 План:")
    print(article['outline'])
    print("\n📄 Содержание:")
    print(article['content'])

if __name__ == "__main__":
    main()
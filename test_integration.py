# schemas.py
"""
JSON-схемы для структурированных данных
"""
from typing import Dict, Any

def schema_outline(level: str) -> Dict[str, Any]:
    """Схема для outline"""
    return {
        "name": f"{level}_outline",
        "schema": {
            "type": "object",
            "properties": {
                "title": {"type": "string"},
                "goals": {"type": "array", "items": {"type": "string"}},
                "outline": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "heading": {"type": "string"},
                            "notes": {"type": "string"}
                        },
                        "required": ["heading"]
                    }
                }
            },
            "required": ["title", "outline"]
        }
    }
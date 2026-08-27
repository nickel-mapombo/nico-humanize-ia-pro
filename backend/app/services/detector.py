"""AI Content Detection Service"""

import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)

class DetectorService:
    """Service for detecting AI-generated content"""
    
    def __init__(self):
        self.patterns = self._load_patterns()
    
    def _load_patterns(self) -> Dict[str, list]:
        """Load AI detection patterns"""
        return {
            "fr": [
                "intelligence artificielle",
                "algorithme",
                "il est important de noter que",
                "les résultats montrent que",
            ],
            "en": [
                "artificial intelligence",
                "algorithm",
                "it is important to note that",
                "the results show that",
            ]
        }
    
    async def detect(self, text: str, language: str = "fr") -> Dict[str, Any]:
        """Detect AI patterns in text"""
        patterns_found = []
        patterns_list = self.patterns.get(language, [])
        
        for pattern in patterns_list:
            if pattern.lower() in text.lower():
                patterns_found.append({
                    "text": pattern,
                    "severity": "high",
                    "suggestions": [f"Replace '{pattern}' with a more natural expression"]
                })
        
        ai_score = min(100, len(patterns_found) * 15)
        
        return {
            "patterns": patterns_found,
            "ai_score": ai_score,
            "is_ai_generated": ai_score > 50
        }
    
    async def detect_multi_tool(self, text: str) -> Dict[str, Any]:
        """Detect AI content using multiple tool simulations"""
        return {
            "turnitin": 25,
            "zerogpt": 30,
            "copyleaks": 20,
            "writer": 35,
            "quillbot": 28,
            "originality": 32,
            "global_score": 28.5
        }

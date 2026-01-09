"""
Question model for the Quizzler Pro application.
Stores question data including text, answer, category, and difficulty.
"""


class Question:
    """Represents a single quiz question."""
    
    def __init__(self, q_text: str, q_answer: str, category: str = "", difficulty: str = ""):
        """
        Initialize a Question object.
        
        Args:
            q_text: The question text
            q_answer: The correct answer ("True" or "False")
            category: The question category
            difficulty: The difficulty level (easy, medium, hard)
        """
        self.text = q_text
        self.answer = q_answer
        self.category = category
        self.difficulty = difficulty
    
    def __repr__(self):
        return f"Question('{self.text[:30]}...', answer='{self.answer}')"

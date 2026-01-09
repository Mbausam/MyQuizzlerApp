"""
Quiz Brain module for managing quiz game logic.
Handles scoring, streaks, time tracking, and game state.
"""
import time


class QuizBrain:
    """Manages the quiz game state and logic."""
    
    def __init__(self, q_list: list):
        """
        Initialize the QuizBrain with a list of questions.
        
        Args:
            q_list: List of Question objects
        """
        self.question_number = 0
        self.score = 0
        self.question_list = q_list
        self.current_question = None
        
        # Streak tracking
        self.current_streak = 0
        self.best_streak = 0
        
        # Time tracking
        self.start_time = None
        self.end_time = None
        
        # Statistics
        self.correct_answers = 0
        self.wrong_answers = 0
    
    def start_quiz(self):
        """Start the quiz timer."""
        self.start_time = time.time()
    
    def end_quiz(self):
        """End the quiz and record finish time."""
        self.end_time = time.time()
    
    def get_elapsed_time(self) -> float:
        """Get total elapsed time in seconds."""
        if self.start_time is None:
            return 0
        end = self.end_time if self.end_time else time.time()
        return end - self.start_time
    
    def get_formatted_time(self) -> str:
        """Get elapsed time as formatted string (mm:ss)."""
        elapsed = int(self.get_elapsed_time())
        minutes = elapsed // 60
        seconds = elapsed % 60
        return f"{minutes}m {seconds}s"
    
    def still_has_questions(self) -> bool:
        """Check if there are more questions available."""
        return self.question_number < len(self.question_list)
    
    def get_progress(self) -> float:
        """Get quiz progress as percentage (0-100)."""
        if len(self.question_list) == 0:
            return 0
        return (self.question_number / len(self.question_list)) * 100
    
    def next_question(self) -> str:
        """
        Advance to and return the next question text.
        
        Returns:
            The formatted question string
        """
        self.current_question = self.question_list[self.question_number]
        self.question_number += 1
        return f"Q.{self.question_number}: {self.current_question.text}"
    
    def get_streak_message(self) -> str:
        """Get motivational message based on current streak."""
        if self.current_streak >= 10:
            return "UNSTOPPABLE! 🔥🔥🔥"
        elif self.current_streak >= 7:
            return "ON FIRE! 🔥🔥"
        elif self.current_streak >= 5:
            return "Amazing! 🔥"
        elif self.current_streak >= 3:
            return "Nice streak!"
        return ""
    
    def check_answer(self, user_answer: str) -> bool:
        """
        Check if the user's answer is correct and update score.
        
        Args:
            user_answer: The user's answer ("True" or "False")
        
        Returns:
            True if answer is correct, False otherwise
        """
        correct_answer = self.current_question.answer
        is_correct = user_answer.lower() == correct_answer.lower()
        
        if is_correct:
            # Update streak
            self.current_streak += 1
            if self.current_streak > self.best_streak:
                self.best_streak = self.current_streak
            
            # Simple scoring: 1 point per correct answer
            self.score += 1
            self.correct_answers += 1
        else:
            # Reset streak on wrong answer
            self.current_streak = 0
            self.wrong_answers += 1
        
        return is_correct
    
    def get_score_display(self) -> str:
        """Get formatted score string."""
        return f"{self.score}"
    
    def get_accuracy(self) -> float:
        """Get accuracy percentage."""
        total = self.correct_answers + self.wrong_answers
        if total == 0:
            return 0
        return (self.correct_answers / total) * 100
    
    def get_stats(self) -> dict:
        """Get complete quiz statistics."""
        return {
            "score": self.score,
            "correct": self.correct_answers,
            "wrong": self.wrong_answers,
            "total": len(self.question_list),
            "accuracy": self.get_accuracy(),
            "time": self.get_formatted_time(),
            "best_streak": self.best_streak,
        }

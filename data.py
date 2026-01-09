"""
Data module for fetching quiz questions from Open Trivia Database API.
Supports category selection, difficulty levels, and configurable question counts.
"""
import requests
import html
import time

# API Configuration
API_BASE_URL = "https://opentdb.com/api.php"
CATEGORY_API_URL = "https://opentdb.com/api_category.php"

# All available categories from Open Trivia DB
CATEGORIES = {
    0: "Any Category",
    9: "General Knowledge",
    10: "Entertainment: Books",
    11: "Entertainment: Film",
    12: "Entertainment: Music",
    13: "Entertainment: Musicals & Theatres",
    14: "Entertainment: Television",
    15: "Entertainment: Video Games",
    16: "Entertainment: Board Games",
    17: "Science & Nature",
    18: "Science: Computers",
    19: "Science: Mathematics",
    20: "Mythology",
    21: "Sports",
    22: "Geography",
    23: "History",
    24: "Politics",
    25: "Art",
    26: "Celebrities",
    27: "Animals",
    28: "Vehicles",
    29: "Entertainment: Comics",
    30: "Science: Gadgets",
    31: "Entertainment: Anime & Manga",
    32: "Entertainment: Cartoons & Animations",
}

# Difficulty levels
DIFFICULTIES = ["any", "easy", "medium", "hard"]

# Fallback questions if API fails
FALLBACK_QUESTIONS = [
    {
        "category": "Science: Computers",
        "type": "boolean",
        "difficulty": "medium",
        "question": "The HTML5 standard was published in 2014.",
        "correct_answer": "True",
    },
    {
        "category": "Science: Computers",
        "type": "boolean",
        "difficulty": "medium",
        "question": "The first computer bug was formed by faulty wires.",
        "correct_answer": "False",
    },
    {
        "category": "Science: Computers",
        "type": "boolean",
        "difficulty": "easy",
        "question": "Linus Torvalds created Linux and Git.",
        "correct_answer": "True",
    },
    {
        "category": "Science: Computers",
        "type": "boolean",
        "difficulty": "easy",
        "question": "The programming language 'Python' is based off a modified version of 'JavaScript'.",
        "correct_answer": "False",
    },
    {
        "category": "Science: Computers",
        "type": "boolean",
        "difficulty": "easy",
        "question": "'HTML' stands for Hypertext Markup Language.",
        "correct_answer": "True",
    },
    {
        "category": "General Knowledge",
        "type": "boolean",
        "difficulty": "easy",
        "question": "The Great Wall of China is visible from space.",
        "correct_answer": "False",
    },
    {
        "category": "General Knowledge",
        "type": "boolean",
        "difficulty": "medium",
        "question": "A group of crows is called a murder.",
        "correct_answer": "True",
    },
    {
        "category": "Science & Nature",
        "type": "boolean",
        "difficulty": "easy",
        "question": "Water boils at 100 degrees Celsius at sea level.",
        "correct_answer": "True",
    },
    {
        "category": "History",
        "type": "boolean",
        "difficulty": "medium",
        "question": "The Titanic sank in 1912.",
        "correct_answer": "True",
    },
    {
        "category": "Geography",
        "type": "boolean",
        "difficulty": "easy",
        "question": "Australia is wider than the Moon.",
        "correct_answer": "True",
    },
]


def fetch_questions(amount: int = 10, category: int = 0, difficulty: str = "any") -> list:
    """
    Fetch trivia questions from the Open Trivia Database API.
    Uses smart retry logic for categories with limited True/False questions.
    
    Args:
        amount: Number of questions to fetch (max 50)
        category: Category ID (0 for any category)
        difficulty: 'easy', 'medium', 'hard', or 'any'
    
    Returns:
        List of question dictionaries with decoded HTML entities
    """
    
    def make_request(amt, cat, diff):
        """Helper to make API request with given parameters and rate limit handling."""
        params = {
            "amount": min(amt, 50),
            "type": "boolean",
        }
        if cat > 0:
            params["category"] = cat
        if diff != "any":
            params["difficulty"] = diff.lower()
        
        # Retry up to 3 times for 429 errors
        for attempt in range(3):
            try:
                response = requests.get(API_BASE_URL, params=params, timeout=10)
                
                # Check specifically for rate limit
                if response.status_code == 429:
                    wait_time = (2 ** attempt) + 1  # 2s, 3s, 5s...
                    print(f"Rate limit hit. Waiting {wait_time}s...")
                    time.sleep(wait_time)
                    continue
                    
                response.raise_for_status()
                return response.json()
                
            except requests.RequestException as e:
                if attempt == 2:  # Last attempt
                    raise e
                # For other errors (timeout, connection), maybe wait a bit too?
                # But primarily we care about 429 here.
        
        # If we exit loop without returning
        return {"response_code": -1}
    
    def decode_questions(questions):
        """Decode HTML entities in questions."""
        for q in questions:
            q["question"] = html.unescape(q["question"])
            q["correct_answer"] = html.unescape(q["correct_answer"])
            q["category"] = html.unescape(q["category"])
        return questions
    
    try:
        # Attempt 1: Strict request (specified amount, category, difficulty)
        data = make_request(amount, category, difficulty)
        if data.get("response_code") == 0:
            return decode_questions(data.get("results", []))
        
        # Strategies to try if strict request fails (only if specific category requested)
        if category > 0:
            print(f"Precise match not found for category {category}. modifying constraints...")
            
            # Attempt 2: Relax difficulty (keep amount and category)
            if difficulty != "any":
                print("Trying any difficulty...")
                data = make_request(amount, category, "any")
                if data.get("response_code") == 0:
                    return decode_questions(data.get("results", []))

            # Attempt 3: Reduce amount to 10 (keep category, try any difficulty)
            if amount > 10:
                print("Trying 10 questions...")
                data = make_request(10, category, "any")
                if data.get("response_code") == 0:
                    return decode_questions(data.get("results", []))

            # Attempt 4: Reduce amount to 5 (keep category, try any difficulty)
            if amount > 5:
                print("Trying 5 questions...")
                data = make_request(5, category, "any")
                if data.get("response_code") == 0:
                    return decode_questions(data.get("results", []))

        # If we are here, we failed to find questions for the specific category
        # Do NOT fall back to random category. Return empty list to signal failure to UI.
        print(f"Could not find enough questions for category {category}.")
        return []
            
    except requests.RequestException as e:
        print(f"API request failed: {e}")
        return []


def get_category_name(category_id: int) -> str:
    """Get the display name for a category ID."""
    return CATEGORIES.get(category_id, "Unknown")


def get_all_categories() -> dict:
    """Return all available categories."""
    return CATEGORIES.copy()


# For backwards compatibility with original code
question_data = FALLBACK_QUESTIONS

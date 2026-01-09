"""
Quizzler Pro - Premium Quiz User Interface
A beautiful, modern Tkinter GUI with animations, progress tracking,
and multiple screens (Welcome, Quiz, Results).
"""
import tkinter as tk
from tkinter import ttk, messagebox
from quiz_brain import QuizBrain
from data import fetch_questions, get_all_categories, DIFFICULTIES
from question_model import Question

# Color Theme
THEME_COLOR = "#375362"
BACKGROUND_COLOR = "#1a1a2e"
CARD_COLOR = "#16213e"
ACCENT_COLOR = "#0f3460"
TEXT_COLOR = "#ffffff"
SECONDARY_TEXT = "#a0a0a0"
CORRECT_COLOR = "#00c853"
WRONG_COLOR = "#ff5252"
STREAK_COLOR = "#ff9800"
TIMER_WARNING_COLOR = "#ff5252"
PROGRESS_COLOR = "#4fc3f7"

# Fonts
TITLE_FONT = ("Segoe UI", 32, "bold")
HEADING_FONT = ("Segoe UI", 18, "bold")
QUESTION_FONT = ("Segoe UI", 16)
BUTTON_FONT = ("Segoe UI", 12, "bold")
SCORE_FONT = ("Segoe UI", 14, "bold")
STATS_FONT = ("Segoe UI", 24, "bold")
LABEL_FONT = ("Segoe UI", 11)


class QuizInterface:
    """Main quiz application interface with multiple screens."""
    
    def __init__(self):
        """Initialize the main application window."""
        self.window = tk.Tk()
        self.window.title("Quizzler Pro 🧠")
        self.window.config(padx=20, pady=20, bg=BACKGROUND_COLOR)
        self.window.resizable(False, False)
        
        # Quiz state
        self.quiz = None
        self.timer_enabled = False
        self.time_per_question = 15
        self.timer_id = None
        self.remaining_time = 0
        
        # Settings (these persist across screens)
        self.selected_category_id = 0
        self.selected_category_name = "Any Category"
        self.selected_difficulty = tk.StringVar(value="any")
        self.selected_amount = tk.IntVar(value=15)
        self.timer_enabled_var = tk.BooleanVar(value=False)
        
        # Load images
        self.true_image = tk.PhotoImage(file="images/true.png")
        self.false_image = tk.PhotoImage(file="images/false.png")
        
        # Container for screens
        self.current_screen = None
        
        # Show welcome screen
        self.show_welcome_screen()
        
        self.window.mainloop()
    
    def clear_screen(self):
        """Remove all widgets from the current screen."""
        for widget in self.window.winfo_children():
            widget.destroy()
    
    # ==================== WELCOME SCREEN ====================
    
    def show_welcome_screen(self):
        """Display the welcome/settings screen."""
        self.clear_screen()
        
        # Main container
        main_frame = tk.Frame(self.window, bg=BACKGROUND_COLOR)
        main_frame.pack(fill="both", expand=True)
        
        # Title with brain emoji
        title_frame = tk.Frame(main_frame, bg=BACKGROUND_COLOR)
        title_frame.pack(pady=(20, 30))
        
        title_label = tk.Label(
            title_frame,
            text="🧠 QUIZZLER PRO",
            font=TITLE_FONT,
            fg=TEXT_COLOR,
            bg=BACKGROUND_COLOR
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            title_frame,
            text="Test Your Knowledge",
            font=LABEL_FONT,
            fg=SECONDARY_TEXT,
            bg=BACKGROUND_COLOR
        )
        subtitle_label.pack(pady=(5, 0))
        
        # Settings card
        settings_frame = tk.Frame(
            main_frame,
            bg=CARD_COLOR,
            padx=30,
            pady=25,
            highlightbackground=ACCENT_COLOR,
            highlightthickness=2
        )
        settings_frame.pack(pady=10)
        
        # Category selection
        category_label = tk.Label(
            settings_frame,
            text="📚 Category",
            font=HEADING_FONT,
            fg=TEXT_COLOR,
            bg=CARD_COLOR
        )
        category_label.pack(anchor="w", pady=(0, 5))
        
        categories = get_all_categories()
        category_names = list(categories.values())
        category_ids = list(categories.keys())
        
        self.category_combo = ttk.Combobox(
            settings_frame,
            values=category_names,
            font=LABEL_FONT,
            width=35,
            state="readonly"
        )
        self.category_combo.current(0)
        self.category_combo.pack(pady=(0, 15))
        
        # Store mapping for later use
        self.category_mapping = dict(zip(category_names, category_ids))
        
        # Difficulty selection
        diff_label = tk.Label(
            settings_frame,
            text="🎯 Difficulty",
            font=HEADING_FONT,
            fg=TEXT_COLOR,
            bg=CARD_COLOR
        )
        diff_label.pack(anchor="w", pady=(0, 5))
        
        diff_frame = tk.Frame(settings_frame, bg=CARD_COLOR)
        diff_frame.pack(fill="x", pady=(0, 15))
        
        difficulties = [("Any", "any"), ("Easy", "easy"), ("Medium", "medium"), ("Hard", "hard")]
        for text, value in difficulties:
            rb = tk.Radiobutton(
                diff_frame,
                text=text,
                variable=self.selected_difficulty,
                value=value,
                font=LABEL_FONT,
                fg=TEXT_COLOR,
                bg=CARD_COLOR,
                selectcolor=ACCENT_COLOR,
                activebackground=CARD_COLOR,
                activeforeground=TEXT_COLOR
            )
            rb.pack(side="left", padx=(0, 15))
        
        # Question count
        count_label = tk.Label(
            settings_frame,
            text="🔢 Number of Questions",
            font=HEADING_FONT,
            fg=TEXT_COLOR,
            bg=CARD_COLOR
        )
        count_label.pack(anchor="w", pady=(0, 5))
        
        count_frame = tk.Frame(settings_frame, bg=CARD_COLOR)
        count_frame.pack(fill="x", pady=(0, 15))
        
        counts = [15, 25, 35, 50]
        for count in counts:
            rb = tk.Radiobutton(
                count_frame,
                text=str(count),
                variable=self.selected_amount,
                value=count,
                font=LABEL_FONT,
                fg=TEXT_COLOR,
                bg=CARD_COLOR,
                selectcolor=ACCENT_COLOR,
                activebackground=CARD_COLOR,
                activeforeground=TEXT_COLOR
            )
            rb.pack(side="left", padx=(0, 20))
        
        # Timer toggle
        timer_frame = tk.Frame(settings_frame, bg=CARD_COLOR)
        timer_frame.pack(fill="x", pady=(5, 10))
        
        timer_check = tk.Checkbutton(
            timer_frame,
            text="⏱️ Enable Timer (15s per question)",
            variable=self.timer_enabled_var,
            font=LABEL_FONT,
            fg=TEXT_COLOR,
            bg=CARD_COLOR,
            selectcolor=ACCENT_COLOR,
            activebackground=CARD_COLOR,
            activeforeground=TEXT_COLOR
        )
        timer_check.pack(anchor="w")
        
        # Start button
        start_btn = tk.Button(
            main_frame,
            text="🚀 START QUIZ",
            font=BUTTON_FONT,
            bg=CORRECT_COLOR,
            fg=TEXT_COLOR,
            activebackground=CORRECT_COLOR,
            activeforeground=TEXT_COLOR,
            padx=40,
            pady=12,
            bd=0,
            cursor="hand2",
            command=self.start_quiz
        )
        start_btn.pack(pady=25)
        
        # Hover effect
        start_btn.bind("<Enter>", lambda e: start_btn.config(bg="#00e676"))
        start_btn.bind("<Leave>", lambda e: start_btn.config(bg=CORRECT_COLOR))
    
    def start_quiz(self):
        """Initialize and start a new quiz with selected settings."""
        # Get selected options from combo if it exists (first start)
        if hasattr(self, 'category_combo') and self.category_combo.winfo_exists():
            category_name = self.category_combo.get()
            self.selected_category_id = self.category_mapping.get(category_name, 0)
            self.selected_category_name = category_name
        
        # Use stored settings
        category_id = self.selected_category_id
        difficulty = self.selected_difficulty.get()
        amount = self.selected_amount.get()
        self.timer_enabled = self.timer_enabled_var.get()
        
        # Fetch questions from API
        question_data = fetch_questions(amount, category_id, difficulty)
        
        if not question_data:
            messagebox.showwarning(
                title="Not Enough Questions",
                message="Sorry, we couldn't find enough questions with these settings.\n\n"
                        "Please try:\n"
                        "• Selecting a different category\n"
                        "• Reducing the number of questions\n"
                        "• Choosing 'Any' difficulty"
            )
            return

        # Create Question objects
        question_bank = []
        for q in question_data:
            question = Question(
                q_text=q["question"],
                q_answer=q["correct_answer"],
                category=q.get("category", ""),
                difficulty=q.get("difficulty", "")
            )
            question_bank.append(question)
        
        # Initialize quiz brain
        self.quiz = QuizBrain(question_bank)
        self.quiz.start_quiz()
        
        # Show quiz screen
        self.show_quiz_screen()
    
    # ==================== QUIZ SCREEN ====================
    
    def show_quiz_screen(self):
        """Display the main quiz interface."""
        self.clear_screen()
        
        # Top bar with score, streak, timer
        top_frame = tk.Frame(self.window, bg=BACKGROUND_COLOR)
        top_frame.pack(fill="x", pady=(10, 15))
        
        # Score display
        score_frame = tk.Frame(top_frame, bg=BACKGROUND_COLOR)
        score_frame.pack(side="left")
        
        self.score_label = tk.Label(
            score_frame,
            text="Score: 0",
            font=SCORE_FONT,
            fg=TEXT_COLOR,
            bg=BACKGROUND_COLOR
        )
        self.score_label.pack(side="left")
        
        # Streak display
        self.streak_label = tk.Label(
            top_frame,
            text="",
            font=SCORE_FONT,
            fg=STREAK_COLOR,
            bg=BACKGROUND_COLOR
        )
        self.streak_label.pack(side="left", padx=30)
        
        # Timer display (if enabled)
        self.timer_label = tk.Label(
            top_frame,
            text="",
            font=SCORE_FONT,
            fg=TEXT_COLOR,
            bg=BACKGROUND_COLOR
        )
        self.timer_label.pack(side="right")
        
        # Progress bar
        progress_frame = tk.Frame(self.window, bg=BACKGROUND_COLOR)
        progress_frame.pack(fill="x", pady=(0, 15))
        
        self.progress_var = tk.DoubleVar(value=0)
        style = ttk.Style()
        style.theme_use('default')
        style.configure(
            "Custom.Horizontal.TProgressbar",
            troughcolor=CARD_COLOR,
            background=PROGRESS_COLOR,
            thickness=8
        )
        
        self.progress_bar = ttk.Progressbar(
            progress_frame,
            style="Custom.Horizontal.TProgressbar",
            variable=self.progress_var,
            maximum=100,
            length=400
        )
        self.progress_bar.pack(fill="x")
        
        # Progress text
        self.progress_text = tk.Label(
            progress_frame,
            text="Question 0/0",
            font=LABEL_FONT,
            fg=SECONDARY_TEXT,
            bg=BACKGROUND_COLOR
        )
        self.progress_text.pack(pady=(5, 0))
        
        # Question canvas
        self.canvas = tk.Canvas(
            self.window,
            width=450,
            height=280,
            bg=CARD_COLOR,
            highlightthickness=2,
            highlightbackground=ACCENT_COLOR
        )
        self.canvas.pack(pady=20)
        
        self.question_text = self.canvas.create_text(
            225,
            140,
            width=400,
            text="Loading question...",
            fill=TEXT_COLOR,
            font=QUESTION_FONT
        )
        
        # Buttons frame
        buttons_frame = tk.Frame(self.window, bg=BACKGROUND_COLOR)
        buttons_frame.pack(pady=15)
        
        # True button
        self.true_button = tk.Button(
            buttons_frame,
            image=self.true_image,
            highlightthickness=0,
            bd=0,
            bg=BACKGROUND_COLOR,
            activebackground=BACKGROUND_COLOR,
            cursor="hand2",
            command=self.answer_true
        )
        self.true_button.pack(side="left", padx=25)
        
        # False button
        self.false_button = tk.Button(
            buttons_frame,
            image=self.false_image,
            highlightthickness=0,
            bd=0,
            bg=BACKGROUND_COLOR,
            activebackground=BACKGROUND_COLOR,
            cursor="hand2",
            command=self.answer_false
        )
        self.false_button.pack(side="left", padx=25)
        
        # Add button labels
        btn_labels_frame = tk.Frame(self.window, bg=BACKGROUND_COLOR)
        btn_labels_frame.pack()
        
        true_label = tk.Label(
            btn_labels_frame,
            text="TRUE",
            font=BUTTON_FONT,
            fg=CORRECT_COLOR,
            bg=BACKGROUND_COLOR
        )
        true_label.pack(side="left", padx=45)
        
        false_label = tk.Label(
            btn_labels_frame,
            text="FALSE",
            font=BUTTON_FONT,
            fg=WRONG_COLOR,
            bg=BACKGROUND_COLOR
        )
        false_label.pack(side="left", padx=45)
        
        # Load first question
        self.get_next_question()
    
    def get_next_question(self):
        """Load and display the next question."""
        # Cancel any existing timer
        if self.timer_id:
            self.window.after_cancel(self.timer_id)
            self.timer_id = None
        
        # Update progress
        progress = self.quiz.get_progress()
        self.progress_var.set(progress)
        self.progress_text.config(
            text=f"Question {self.quiz.question_number}/{len(self.quiz.question_list)}"
        )
        
        if self.quiz.still_has_questions():
            # Get next question
            q_text = self.quiz.next_question()
            self.canvas.itemconfig(self.question_text, text=q_text)
            self.canvas.config(bg=CARD_COLOR)
            
            # Update progress after getting question
            self.progress_text.config(
                text=f"Question {self.quiz.question_number}/{len(self.quiz.question_list)}"
            )
            
            # Enable buttons
            self.true_button.config(state="normal")
            self.false_button.config(state="normal")
            
            # Start timer if enabled
            if self.timer_enabled:
                self.remaining_time = self.time_per_question
                self.update_timer()
        else:
            # Quiz complete
            self.quiz.end_quiz()
            self.show_results_screen()
    
    def update_timer(self):
        """Update the countdown timer display."""
        if self.remaining_time >= 0:
            # Update timer display
            color = TIMER_WARNING_COLOR if self.remaining_time <= 5 else TEXT_COLOR
            self.timer_label.config(
                text=f"⏱️ {self.remaining_time}s",
                fg=color
            )
            
            if self.remaining_time == 0:
                # Time's up - treat as wrong answer
                self.give_feedback(False)
                return
            
            self.remaining_time -= 1
            self.timer_id = self.window.after(1000, self.update_timer)
    
    def answer_true(self):
        """Handle True button click."""
        self.check_answer("True")
    
    def answer_false(self):
        """Handle False button click."""
        self.check_answer("False")
    
    def check_answer(self, user_answer: str):
        """Check the user's answer and show feedback."""
        # Cancel timer
        if self.timer_id:
            self.window.after_cancel(self.timer_id)
            self.timer_id = None
        
        # Disable buttons during feedback
        self.true_button.config(state="disabled")
        self.false_button.config(state="disabled")
        
        # Check answer
        is_correct = self.quiz.check_answer(user_answer)
        
        # Show feedback
        self.give_feedback(is_correct)
    
    def give_feedback(self, is_correct: bool):
        """Display visual feedback for answer."""
        # Flash canvas color
        if is_correct:
            self.canvas.config(bg=CORRECT_COLOR)
        else:
            self.canvas.config(bg=WRONG_COLOR)
        
        # Update score display
        self.score_label.config(text=f"Score: {self.quiz.score}")
        
        # Update streak display with motivational message
        if self.quiz.current_streak >= 3:
            streak_msg = self.quiz.get_streak_message()
            streak_text = f"🔥 {self.quiz.current_streak} Streak! {streak_msg}"
            self.streak_label.config(text=streak_text)
        else:
            self.streak_label.config(text="")
        
        # Clear timer display during feedback
        if self.timer_enabled:
            self.timer_label.config(text="", fg=TEXT_COLOR)
        
        # Move to next question after delay
        self.window.after(1000, self.get_next_question)
    
    # ==================== RESULTS SCREEN ====================
    
    def show_results_screen(self):
        """Display the quiz results and statistics."""
        self.clear_screen()
        
        stats = self.quiz.get_stats()
        
        # Main container
        main_frame = tk.Frame(self.window, bg=BACKGROUND_COLOR)
        main_frame.pack(fill="both", expand=True, pady=20)
        
        # Trophy header
        header_label = tk.Label(
            main_frame,
            text="🏆 QUIZ COMPLETE! 🏆",
            font=TITLE_FONT,
            fg=TEXT_COLOR,
            bg=BACKGROUND_COLOR
        )
        header_label.pack(pady=(10, 25))
        
        # Stats card
        stats_frame = tk.Frame(
            main_frame,
            bg=CARD_COLOR,
            padx=40,
            pady=30,
            highlightbackground=ACCENT_COLOR,
            highlightthickness=2
        )
        stats_frame.pack(pady=10)
        
        # Final Score
        score_label = tk.Label(
            stats_frame,
            text=f"Final Score: {stats['score']}",
            font=STATS_FONT,
            fg=CORRECT_COLOR,
            bg=CARD_COLOR
        )
        score_label.pack(pady=(0, 10))
        
        # Correct/Wrong
        result_text = f"{stats['correct']}/{stats['total']} correct"
        result_label = tk.Label(
            stats_frame,
            text=result_text,
            font=HEADING_FONT,
            fg=TEXT_COLOR,
            bg=CARD_COLOR
        )
        result_label.pack(pady=5)
        
        # Accuracy
        accuracy_color = CORRECT_COLOR if stats['accuracy'] >= 70 else (STREAK_COLOR if stats['accuracy'] >= 50 else WRONG_COLOR)
        accuracy_label = tk.Label(
            stats_frame,
            text=f"Accuracy: {stats['accuracy']:.1f}%",
            font=HEADING_FONT,
            fg=accuracy_color,
            bg=CARD_COLOR
        )
        accuracy_label.pack(pady=5)
        
        # Time
        time_label = tk.Label(
            stats_frame,
            text=f"⏱️ Time: {stats['time']}",
            font=HEADING_FONT,
            fg=SECONDARY_TEXT,
            bg=CARD_COLOR
        )
        time_label.pack(pady=5)
        
        # Best Streak
        if stats['best_streak'] > 0:
            streak_label = tk.Label(
                stats_frame,
                text=f"🔥 Best Streak: {stats['best_streak']}",
                font=HEADING_FONT,
                fg=STREAK_COLOR,
                bg=CARD_COLOR
            )
            streak_label.pack(pady=5)
        
        # Performance message
        if stats['accuracy'] >= 90:
            message = "🌟 Outstanding! You're a genius!"
        elif stats['accuracy'] >= 70:
            message = "👏 Great job! Impressive knowledge!"
        elif stats['accuracy'] >= 50:
            message = "👍 Good effort! Keep learning!"
        else:
            message = "💪 Practice makes perfect!"
        
        message_label = tk.Label(
            stats_frame,
            text=message,
            font=LABEL_FONT,
            fg=SECONDARY_TEXT,
            bg=CARD_COLOR
        )
        message_label.pack(pady=(15, 0))
        
        # Buttons frame
        buttons_frame = tk.Frame(main_frame, bg=BACKGROUND_COLOR)
        buttons_frame.pack(pady=25)
        
        # Play Again button
        play_again_btn = tk.Button(
            buttons_frame,
            text="🔄 Play Again",
            font=BUTTON_FONT,
            bg=CORRECT_COLOR,
            fg=TEXT_COLOR,
            activebackground=CORRECT_COLOR,
            activeforeground=TEXT_COLOR,
            padx=25,
            pady=10,
            bd=0,
            cursor="hand2",
            command=self.start_quiz
        )
        play_again_btn.pack(side="left", padx=10)
        
        # Hover effects
        play_again_btn.bind("<Enter>", lambda e: play_again_btn.config(bg="#00e676"))
        play_again_btn.bind("<Leave>", lambda e: play_again_btn.config(bg=CORRECT_COLOR))
        
        # Change Settings button
        settings_btn = tk.Button(
            buttons_frame,
            text="⚙️ Change Settings",
            font=BUTTON_FONT,
            bg=ACCENT_COLOR,
            fg=TEXT_COLOR,
            activebackground=ACCENT_COLOR,
            activeforeground=TEXT_COLOR,
            padx=25,
            pady=10,
            bd=0,
            cursor="hand2",
            command=self.show_welcome_screen
        )
        settings_btn.pack(side="left", padx=10)
        
        settings_btn.bind("<Enter>", lambda e: settings_btn.config(bg=THEME_COLOR))
        settings_btn.bind("<Leave>", lambda e: settings_btn.config(bg=ACCENT_COLOR))

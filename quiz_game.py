#!/usr/bin/env python3
"""
Quiz Application - A console-based quiz game with difficulty levels

This program is a simple quiz application that:
- Allows users to select difficulty levels (Easy, Medium, Hard)
- Randomly selects 5 questions from the chosen difficulty
- Tracks user score and provides feedback
- Includes replay functionality
- Features proper error handling and user-friendly interface

Author: AI Assistant
Date: March 2026
"""

import random
import sys
from typing import List, Dict, Tuple


def display_welcome_message() -> None:
    """
    Display the welcome message and game instructions.
    """
    print("=" * 60)
    print("🎮 WELCOME TO THE QUIZ CHALLENGE! 🎮")
    print("=" * 60)
    print("Instructions:")
    print("- Select a difficulty level")
    print("- Answer 5 randomly selected questions")
    print("- Each question has 4 options (A, B, C, D)")
    print("- Type your answer and press Enter")
    print("- Get feedback after each question")
    print("- See your final score and performance message")
    print("=" * 60)
    print()


def get_user_name() -> str:
    """
    Get the user's name for personalized experience.
    
    Returns:
        str: The user's name
    """
    while True:
        name = input("What's your name? ").strip()
        if name and name.replace(" ", "").isalpha():
            return name
        print("Please enter a valid name (letters only).")


def select_difficulty() -> str:
    """
    Prompt user to select a difficulty level.
    
    Returns:
        str: The selected difficulty level ('easy', 'medium', or 'hard')
    """
    print("\n🎯 SELECT DIFFICULTY LEVEL:")
    print("1. Easy   - Basic questions")
    print("2. Medium - Moderate questions") 
    print("3. Hard   - Challenging questions")
    print()
    
    while True:
        try:
            choice = input("Enter your choice (1-3): ").strip()
            
            if choice == '1':
                return 'easy'
            elif choice == '2':
                return 'medium'
            elif choice == '3':
                return 'hard'
            else:
                print("❌ Invalid choice. Please enter 1, 2, or 3.")
                
        except KeyboardInterrupt:
            print("\n\n👋 Thanks for playing! Goodbye!")
            sys.exit(0)
        except Exception as e:
            print(f"❌ Error: {e}. Please try again.")


def get_questions_by_difficulty(difficulty: str) -> List[Dict]:
    """
    Get the question bank for the selected difficulty level.
    
    Args:
        difficulty (str): The difficulty level ('easy', 'medium', 'hard')
    
    Returns:
        List[Dict]: List of questions for the selected difficulty
    """
    
    # Easy difficulty questions
    easy_questions = [
        {
            "question": "What is the capital of France?",
            "options": ["A. London", "B. Berlin", "C. Paris", "D. Madrid"],
            "answer": "C"
        },
        {
            "question": "Which planet is known as the Red Planet?",
            "options": ["A. Venus", "B. Mars", "C. Jupiter", "D. Saturn"],
            "answer": "B"
        },
        {
            "question": "What is 2 + 2?",
            "options": ["A. 3", "B. 4", "C. 5", "D. 6"],
            "answer": "B"
        },
        {
            "question": "What color do you get when you mix blue and yellow?",
            "options": ["A. Green", "B. Purple", "C. Orange", "D. Brown"],
            "answer": "A"
        },
        {
            "question": "How many legs does a spider have?",
            "options": ["A. 6", "B. 8", "C. 10", "D. 12"],
            "answer": "B"
        },
        {
            "question": "What is the largest mammal?",
            "options": ["A. Elephant", "B. Blue Whale", "C. Giraffe", "D. Polar Bear"],
            "answer": "B"
        },
        {
            "question": "Which gas do plants absorb from the atmosphere?",
            "options": ["A. Oxygen", "B. Carbon Dioxide", "C. Nitrogen", "D. Hydrogen"],
            "answer": "B"
        },
        {
            "question": "What is the main component of the Sun?",
            "options": ["A. Oxygen", "B. Carbon", "C. Hydrogen", "D. Helium"],
            "answer": "C"
        }
    ]
    
    # Medium difficulty questions
    medium_questions = [
        {
            "question": "Who wrote 'Romeo and Juliet'?",
            "options": ["A. Charles Dickens", "B. William Shakespeare", "C. Jane Austen", "D. Mark Twain"],
            "answer": "B"
        },
        {
            "question": "What is the chemical symbol for gold?",
            "options": ["A. Go", "B. Gd", "C. Au", "D. Ag"],
            "answer": "C"
        },
        {
            "question": "In which year did World War II end?",
            "options": ["A. 1944", "B. 1945", "C. 1946", "D. 1947"],
            "answer": "B"
        },
        {
            "question": "What is the largest organ in the human body?",
            "options": ["A. Liver", "B. Brain", "C. Skin", "D. Heart"],
            "answer": "C"
        },
        {
            "question": "Which element has the atomic number 1?",
            "options": ["A. Helium", "B. Hydrogen", "C. Lithium", "D. Oxygen"],
            "answer": "B"
        },
        {
            "question": "What is the capital of Australia?",
            "options": ["A. Sydney", "B. Melbourne", "C. Canberra", "D. Perth"],
            "answer": "C"
        },
        {
            "question": "Which planet has the most moons?",
            "options": ["A. Jupiter", "B. Saturn", "C. Uranus", "D. Neptune"],
            "answer": "B"
        },
        {
            "question": "What is the square root of 144?",
            "options": ["A. 11", "B. 12", "C. 13", "D. 14"],
            "answer": "B"
        }
    ]
    
    # Hard difficulty questions
    hard_questions = [
        {
            "question": "Who developed the theory of relativity?",
            "options": ["A. Isaac Newton", "B. Albert Einstein", "C. Niels Bohr", "D. Galileo Galilei"],
            "answer": "B"
        },
        {
            "question": "What is the smallest prime number?",
            "options": ["A. 0", "B. 1", "C. 2", "D. 3"],
            "answer": "C"
        },
        {
            "question": "In computing, what does 'HTTP' stand for?",
            "options": ["A. Hyper Text Transfer Program", "B. High Transfer Text Protocol", "C. Hyper Text Transfer Protocol", "D. High Text Transfer Program"],
            "answer": "C"
        },
        {
            "question": "Which country has the most time zones?",
            "options": ["A. USA", "B. Russia", "C. China", "D. France"],
            "answer": "D"
        },
        {
            "question": "What is the capital of Bhutan?",
            "options": ["A. Thimphu", "B. Paro", "C. Punakha", "D. Phuntsholing"],
            "answer": "A"
        },
        {
            "question": "Which element is liquid at room temperature?",
            "options": ["A. Iron", "B. Mercury", "C. Gold", "D. Silver"],
            "answer": "B"
        },
        {
            "question": "What is the largest desert in the world?",
            "options": ["A. Sahara", "B. Gobi", "C. Antarctic", "D. Arabian"],
            "answer": "C"
        },
        {
            "question": "Who painted the Mona Lisa?",
            "options": ["A. Vincent van Gogh", "B. Pablo Picasso", "C. Leonardo da Vinci", "D. Michelangelo"],
            "answer": "C"
        }
    ]
    
    # Return appropriate question bank based on difficulty
    if difficulty == 'easy':
        return easy_questions
    elif difficulty == 'medium':
        return medium_questions
    else:  # hard
        return hard_questions


def select_random_questions(question_bank: List[Dict], num_questions: int = 5) -> List[Dict]:
    """
    Randomly select a specified number of questions from the question bank.
    
    Args:
        question_bank (List[Dict]): The complete list of questions
        num_questions (int): Number of questions to select (default: 5)
    
    Returns:
        List[Dict]: Randomly selected questions
    """
    # Use random.sample to select unique questions without replacement
    return random.sample(question_bank, min(num_questions, len(question_bank)))


def display_question(question_data: Dict, question_number: int) -> str:
    """
    Display a question and its options to the user.
    
    Args:
        question_data (Dict): Dictionary containing question, options, and answer
        question_number (int): The question number for display
    
    Returns:
        str: The user's answer
    """
    print(f"\n📝 Question {question_number}:")
    print(f"{question_data['question']}")
    print()
    
    # Display options
    for option in question_data['options']:
        print(f"  {option}")
    
    print()
    
    # Get user's answer with validation
    while True:
        try:
            user_answer = input("Your answer (A, B, C, or D): ").strip().upper()
            
            # Validate input
            if user_answer in ['A', 'B', 'C', 'D']:
                return user_answer
            else:
                print("❌ Please enter A, B, C, or D only.")
                
        except KeyboardInterrupt:
            print("\n\n👋 Thanks for playing! Goodbye!")
            sys.exit(0)
        except Exception as e:
            print(f"❌ Error: {e}. Please try again.")


def check_answer(user_answer: str, correct_answer: str) -> bool:
    """
    Check if the user's answer is correct.
    
    Args:
        user_answer (str): The answer provided by the user
        correct_answer (str): The correct answer
    
    Returns:
        bool: True if correct, False otherwise
    """
    return user_answer == correct_answer


def display_feedback(is_correct: bool, correct_answer: str, explanation: str = "") -> None:
    """
    Display feedback to the user about their answer.
    
    Args:
        is_correct (bool): Whether the user's answer was correct
        correct_answer (str): The correct answer
        explanation (str): Additional explanation (optional)
    """
    if is_correct:
        print("✅ CORRECT! Well done! 🎉")
    else:
        print(f"❌ INCORRECT! The correct answer was: {correct_answer}")
    
    if explanation:
        print(f"💡 {explanation}")
    
    print("-" * 40)


def calculate_score_percentage(correct_answers: int, total_questions: int) -> float:
    """
    Calculate the score percentage.
    
    Args:
        correct_answers (int): Number of correct answers
        total_questions (int): Total number of questions
    
    Returns:
        float: Score percentage
    """
    return (correct_answers / total_questions) * 100


def get_performance_message(score_percentage: float) -> str:
    """
    Get a performance message based on the score percentage.
    
    Args:
        score_percentage (float): The user's score percentage
    
    Returns:
        str: Performance message
    """
    if score_percentage >= 90:
        return "🏆 EXCELLENT! You're a quiz master!"
    elif score_percentage >= 70:
        return "👏 GOOD JOB! You know your stuff!"
    elif score_percentage >= 50:
        return "👍 NOT BAD! Keep practicing!"
    else:
        return "📚 TRY AGAIN! Practice makes perfect!"


def display_final_results(
    user_name: str,
    difficulty: str,
    correct_answers: int,
    total_questions: int,
    score_percentage: float,
    performance_message: str,
    questions_and_answers: List[Tuple[str, str, str]]
) -> None:
    """
    Display the final quiz results.
    
    Args:
        user_name (str): The user's name
        difficulty (str): The selected difficulty level
        correct_answers (int): Number of correct answers
        total_questions (int): Total number of questions
        score_percentage (float): Score percentage
        performance_message (str): Performance message
        questions_and_answers (List[Tuple[str, str, str]]): List of (question, user_answer, correct_answer)
    """
    print("\n" + "=" * 60)
    print("🏁 QUIZ COMPLETE! 🏁")
    print("=" * 60)
    print(f"Player: {user_name}")
    print(f"Difficulty: {difficulty.upper()}")
    print(f"Score: {correct_answers}/{total_questions}")
    print(f"Percentage: {score_percentage:.1f}%")
    print(f"Performance: {performance_message}")
    print("=" * 60)
    
    # Display correct answers for review
    print("\n📝 REVIEW OF ANSWERS:")
    print("-" * 40)
    for i, (question, user_answer, correct_answer) in enumerate(questions_and_answers, 1):
        status = "✅" if user_answer == correct_answer else "❌"
        print(f"{i}. {status} {question}")
        print(f"   Your answer: {user_answer}")
        print(f"   Correct answer: {correct_answer}")
        print()
    
    print("=" * 60)


def ask_replay() -> bool:
    """
    Ask the user if they want to play again.
    
    Returns:
        bool: True if user wants to replay, False otherwise
    """
    print("\n🔄 Would you like to play again?")
    
    while True:
        try:
            choice = input("Enter 'yes' to replay or 'no' to quit: ").strip().lower()
            
            if choice in ['yes', 'y', '1', 'true']:
                return True
            elif choice in ['no', 'n', '0', 'false']:
                return False
            else:
                print("❌ Please enter 'yes' or 'no'.")
                
        except KeyboardInterrupt:
            print("\n\n👋 Thanks for playing! Goodbye!")
            sys.exit(0)
        except Exception as e:
            print(f"❌ Error: {e}. Please try again.")


def run_quiz() -> None:
    """
    Main function to run the quiz game.
    """
    # Display welcome message
    display_welcome_message()
    
    # Get user information
    user_name = get_user_name()
    
    playing = True
    
    while playing:
        # Select difficulty
        difficulty = select_difficulty()
        print(f"\n🎯 You selected: {difficulty.upper()} difficulty")
        print("Let's begin!\n")
        
        # Get questions for selected difficulty
        question_bank = get_questions_by_difficulty(difficulty)
        
        # Randomly select 5 questions
        selected_questions = select_random_questions(question_bank, 5)
        
        # Initialize score tracking
        correct_answers = 0
        total_questions = len(selected_questions)
        questions_and_answers = []
        
        # Ask each question
        for i, question_data in enumerate(selected_questions, 1):
            print(f"\n{'='*20} QUESTION {i} OF {total_questions} {'='*20}")
            
            # Display question and get user's answer
            user_answer = display_question(question_data, i)
            
            # Check if answer is correct
            is_correct = check_answer(user_answer, question_data['answer'])
            
            # Update score if correct
            if is_correct:
                correct_answers += 1
            
            # Store for final review
            questions_and_answers.append((
                question_data['question'], 
                user_answer, 
                question_data['answer']
            ))
            
            # Display feedback
            display_feedback(is_correct, question_data['answer'])
        
        # Calculate final score and performance
        score_percentage = calculate_score_percentage(correct_answers, total_questions)
        performance_message = get_performance_message(score_percentage)
        
        # Display final results
        display_final_results(
            user_name, difficulty, correct_answers, total_questions,
            score_percentage, performance_message, questions_and_answers
        )
        
        # Ask if user wants to play again
        playing = ask_replay()
    
    # Farewell message
    print(f"\n👋 Thank you for playing, {user_name}!")
    print("🎉 See you next time!")


def main():
    """
    Main entry point of the program.
    """
    try:
        run_quiz()
    except KeyboardInterrupt:
        print("\n\n👋 Thanks for playing! Goodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ An unexpected error occurred: {e}")
        print("Please try running the program again.")
        sys.exit(1)


if __name__ == "__main__":
    main()
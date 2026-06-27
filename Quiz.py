import sys

def run_quiz():
    # 1. Setup the question bank (Question, Options, Correct Option Index)
    questions = [
        {
            "question": "What is the capital city of France?",
            "options": ["A) Berlin", "B) Madrid", "C) Paris", "D) Rome"],
            "answer": "C"
        },
        {
            "question": "Which programming language is known for its simplicity and readability?",
            "options": ["A) C++", "B) Python", "C) Java", "D) Ruby"],
            "answer": "B"
        },
        {
            "question": "How many continents are there on Earth?",
            "options": ["A) 5", "B) 6", "C) 7", "D) 8"],
            "answer": "C"
        },
        {
            "question": "What is the largest ocean on Earth?",
            "options": ["A) Atlantic Ocean", "B) Indian Ocean", "C) Arctic Ocean", "D) Pacific Ocean"],
            "answer": "D"
        }
    ]

    print("====================================")
    print("  WELCOME TO THE GENERAL KNOWLEDGE QUIZ  ")
    print("====================================\n")
    
    score = 0
    total_questions = len(questions)

    # 2. Loop through the decision engine
    for index, q in enumerate(questions, 1):
        print(f"Question {index}: {q['question']}")
        for option in q['options']:
            print(option)
        
        # Input validation loop
        while True:
            user_answer = input("Your answer (A, B, C, or D): ").strip().upper()
            if user_answer in ['A', 'B', 'C', 'D']:
                break
            print("Invalid input! Please enter A, B, C, or D.")
        
        # Evaluate decision
        if user_answer == q['answer']:
            print("✨ Correct!\n")
            score += 1
        else:
            print(f"❌ Incorrect. The correct answer was {q['answer']}.\n")
            
    # 3. Final Evaluation & Results
    print("====================================")
    print("            QUIZ RESULTS            ")
    print("====================================")
    print(f"Your Final Score: {score}/{total_questions}")
    
    percentage = (score / total_questions) * 100
    print(f"Percentage: {percentage:.1f}%")
    
    # Conditional performance feedback
    if percentage == 100:
        print("Performance: Perfect Score! You're a genius! 🏆")
    elif percentage >= 70:
        print("Performance: Great job! You know your stuff! 🌟")
    elif percentage >= 50:
        print("Performance: Not bad, but room for improvement. 👍")
    else:
        print("Performance: Better luck next time! Keep learning. 📚")
    print("====================================")

if __name__ == "__main__":
    run_quiz()
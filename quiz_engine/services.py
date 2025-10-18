# quiz_engine/services.py
from django.db import models

# Highly Cohesive service: handles ONLY assessment logic.
class QuizEngineService:
    
    # Internal, private storage (Information Hiding) 
    # In a real system, this would be a secure lookup, not in memory.
    __secure_answer_vault = { 
        "Q101": {"q1": "A", "q2": "C"},
        "Q102": {"q1": "B", "q2": "D"}
    }
    
    @staticmethod
    def get_quiz_questions(quiz_id):
        """Abstraction: Provides questions without answers."""
        # Assume a Quiz model exists here.
        if quiz_id == "Q101":
            return {"q1": "What is Django?", "q2": "What is Python?"}
        return None

    def grade_submission(self, student_id, quiz_id, submitted_answers):
        """Cohesion: Core grading logic is centralized here."""
        if quiz_id not in self.__secure_answer_vault:
            return 0, "Quiz not found."
        
        # Accesses hidden, sensitive data (Information Hiding)
        correct_answers = self.__secure_answer_vault.get(quiz_id)
        
        score = 0
        total_questions = len(correct_answers)
        
        for q_id, correct_answer in correct_answers.items():
            if submitted_answers.get(q_id) == correct_answer:
                score += 1
        
        final_percentage = (score / total_questions) * 100
        # Logic to save the score to the Student's progress_tracking_data goes here.
        
        return final_percentage, "Grading complete."
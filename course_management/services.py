# course_management/services.py
from certification.services import CertificationService 

class CourseCompletionService:
    
    @staticmethod
    def finalize_completion(student_id: int, course_id: int, final_score: float):
        """
        Demonstrates Low Coupling by making a clean, minimal API call 
        to the Certification module.
        """
        print(f"LOG: Course {course_id} marked complete for Student {student_id}.")

        # Loosely Coupled Call: Only pass necessary simple types (int, float)
        success, message = CertificationService.request_certificate(
            student_id, 
            course_id, 
            final_score
        )
        
        if success:
            print(f"LOG: Certification initiated successfully. ID: {message}")
        else:
            print(f"LOG: Certification blocked: {message}")
            
        return success
# certification/services.py

class CertificationService:
    """Highly Cohesive: Focuses only on certificate generation/verification."""

    @staticmethod
    def request_certificate(student_id: int, course_id: int, final_score: float):
        """
        Low Coupling: Only needs IDs and the score from the Course/Quiz modules.
        Avoids dependency on full Student/Course objects.
        """
        if final_score < 75.0:
            return False, "Failed to meet minimum score requirement (75%)."
            
        cert_id = f"CERT-{course_id}-{student_id}"
        
        # Implementation Hiding: Complex PDF generation, security signing, 
        # and unique URL creation happens privately within this service.
        
        print(f"DEBUG: Generated certificate {cert_id} for S{student_id}")
        return True, cert_id
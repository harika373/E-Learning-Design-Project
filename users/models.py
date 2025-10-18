from django.contrib.auth.models import AbstractUser
from django.db import models

# --- Abstraction: Base User is the custom AbstractUser ---
class User(AbstractUser):
    """
    The base user model. All users (Student, Instructor) will inherit from this.
    """
    ROLE_CHOICES = (
        ('student', 'Student'),
        ('instructor', 'Instructor'),
    )
    role = models.CharField(max_length=15, choices=ROLE_CHOICES, default='student')
    
    # You can add common fields here, like a profile picture or phone number.
    
    class Meta:
        # We don't make this abstract because AUTH_USER_MODEL must point to a concrete model.
        # Student and Instructor will be related via one-to-one to this base User.
        pass

# --- Inheritance: Student and Instructor roles extend the base User ---
class Student(models.Model):
    """Concrete model for Student role details."""
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True)
    enrolled_courses = models.ManyToManyField(
        'course_management.Course', related_name='students_enrolled', blank=True
    )
    progress_tracking_data = models.JSONField(default=dict)

    # Abstraction: Public method to expose simple action
    def enroll_course(self, course_id):
        # Implementation logic hidden
        pass

class Instructor(models.Model):
    """Concrete model for Instructor role details."""
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True)
    bio = models.TextField(blank=True)
    courses_taught = models.IntegerField(default=0)
    
    # Abstraction: Public method to expose simple action
    def create_course(self, title):
        # Implementation logic hidden
        pass

# Create your models here.

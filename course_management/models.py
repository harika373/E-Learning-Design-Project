from django.db import models
# Note: No need to import User here, we use strings for relationships if 
# the related model is in a different app (demonstrating Low Coupling).

class Course(models.Model):
    """Core course information."""
    title = models.CharField(max_length=200)
    description = models.TextField()
    instructor = models.ForeignKey(
        'users.Instructor', 
        on_delete=models.SET_NULL, 
        null=True,
        # Low Coupling: We only need a pointer (Instructor ID) not the full Instructor object
    )
    published = models.BooleanField(default=False)
    
    def __str__(self):
        return self.title

class Lecture(models.Model):
    """Content unit within a course."""
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lectures')
    title = models.CharField(max_length=200)
    video_url = models.URLField() 
    # Information Hiding: The full URL might be a secure internal path,
    # abstracted away by a streaming service.

    def __str__(self):
        return f"{self.course.title}: {self.title}"

# Create your models here.

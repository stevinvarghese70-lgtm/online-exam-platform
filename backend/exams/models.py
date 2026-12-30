from django.db import models
class Exam(models.Model):
    title=models.CharField(max_length=100)
    opens_at=models.DateTimeField()
    closes_at=models.DateTimeField()
    duration=models.PositiveIntegerField()
    is_published=models.BooleanField(default=False)
    results_released=models.BooleanField(default=False)
    
    def __str__(self):
          return self.title

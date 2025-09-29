from django.db import models
from courses.models import CourseModel

class SubjectModel(models.Model):
  name = models.CharField(max_length=50)
  code = models.CharField(max_length=10, unique=True)
  course = models.ForeignKey(CourseModel, on_delete=models.CASCADE)
  
  class Meta:
    verbose_name_plural = 'Subjects'
    
  def __str__(self):
      return f"{self.name} {self.code}"
  
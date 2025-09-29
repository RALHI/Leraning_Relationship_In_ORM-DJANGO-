from django.db import models
from courses.models import CourseModel

class StudentModel(models.Model):
  name = models.CharField(max_length=100)
  dob = models.DateField(null=True, blank=True)
  contact = models.IntegerField()
  email = models.EmailField(null=False, blank=False)
  course_id = models.OneToOneField(CourseModel, on_delete=models.CASCADE)
  start_date = models.DateField(null=True, blank=True)
  end_date = models.DateField(null=True, blank=True)
  
  class Meta:
    verbose_name_plural = 'Students'
    
  def __str__(self):
      return f'{self.name}-{self.email}'
  

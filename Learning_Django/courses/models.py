from django.db import models

class CourseModel(models.Model):
  
  course_name = models.CharField(max_length=50, null=False, blank=False)
  
  class Meta:
    verbose_name_plural = 'Courses'
    
  def __str__(self):
      return f'{self.course_name}'
  
from django.contrib import admin
from .models import CourseModel

class CourseAdmin(admin.ModelAdmin):
  list_display = ('course_name',)

admin.site.register(CourseModel,CourseAdmin)

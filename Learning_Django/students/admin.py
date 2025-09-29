from django.contrib import admin
from .models import *

class StudentAdmin(admin.ModelAdmin):
  list_display = ('name','dob','contact','email','course_id','start_date','end_date')
  list_filter = ('course_id',)
  search_fields = ('name','start_date')

admin.site.register(StudentModel,StudentAdmin)

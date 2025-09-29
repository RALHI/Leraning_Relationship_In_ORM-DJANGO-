from django.contrib import admin
from .models import SubjectModel

class SubjectAdmin(admin.ModelAdmin):
  list_display = ('name','code','course')
  list_filter = ('course',)
  search_fields = ('code',)
  
admin.site.register(SubjectModel,SubjectAdmin)


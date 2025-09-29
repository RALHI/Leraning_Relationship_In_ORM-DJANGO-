from django.urls import path, include
from rest_framework.routers import DefaultRouter
from students.views import StudentView_admin, StudentListView
from courses.views import CourseView_admin
from .views import *


router = DefaultRouter()

# API for admin
router.register('students', StudentView_admin, basename='students')
router.register('courses', CourseView_admin, basename='courses')

urlpatterns = [
  
  path('landing/', get_students),
  
  path('students/listview/', StudentListView.as_view()),
  # path('api/', include(router.urls))
]

urlpatterns += router.urls
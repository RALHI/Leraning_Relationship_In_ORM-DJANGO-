from django.shortcuts import render
from rest_framework import viewsets
from .models import *
from .serializers import *


#For admin use only
class CourseView_admin(viewsets.ModelViewSet):
  queryset = CourseModel.objects.all()
  serializer_class = CourseSerializers

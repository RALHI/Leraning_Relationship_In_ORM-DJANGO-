from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.generics import ListAPIView
from .models import *
from .serializers import *


#For admin only
class StudentView_admin(viewsets.ModelViewSet):
  queryset = StudentModel.objects.all()
  serializer_class = StudentSerializers


class StudentListView(ListAPIView):
  queryset = StudentModel.objects.all()
  serializer_class = StudentSerializers
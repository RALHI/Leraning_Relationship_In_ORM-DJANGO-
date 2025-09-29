# api/views.py
import requests
from django.http import JsonResponse

def get_students(request):
    response = requests.get("http://127.0.0.1:8000/api/v1/students/listview/").json()
    print(type(response))
    return JsonResponse(response, safe=False)

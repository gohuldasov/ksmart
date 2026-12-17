from django.shortcuts import render

# Create your views here.
from .models import Student
from django.http import JsonResponse
def getdetails(request):
    nm=request.GET.get('nm')
    obj=Student.objects.filter(name=nm)
    if len(obj)>0:
        data = {
            'found':'found',
            'name': obj[0].name,
            'course': obj[0].course_id,
            # Add more fields as necessary
        }
    else:
        data={
            'found':'not found'
        }

    # Return a JsonResponse
    return JsonResponse(data)

def index(request):
    return render(request,'autofilleg/regiform.html')





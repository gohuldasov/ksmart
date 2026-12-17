from django.shortcuts import render
from application.models import Application
from certificate.models import Certificate

import datetime

# Create your views here.


def post_application(request):
    ss=request.session["u_id"]
    ob = Certificate.objects.all()
    context = {
        'w': ob
    }
    if request.method=='POST':
        obj=Application()
        obj.user_id=ss
        obj.certificate_id=request.POST.get('certificate')
        obj.status='pending'
        obj.date=datetime.datetime.today()
        obj.save()
    return render(request, 'application/application.html', context)


def view_application(request):
    obj=Application.objects.all()
    context={
        'x':obj
    }
    return render(request, 'application/application_view.html',context)

def view_application_authority(request):
     obj = Application.objects.all()
     context = {
         'x': obj
     }
     return render(request, 'application/application_view_authority.html', context)

def apprv(request,idd):
    obj=Application.objects.get(application_id=idd)
    obj.status='Approved'
    obj.save()
    return view_application(request)

def reject(request,idd):
    obj=Application.objects.get(application_id=idd)
    obj.status='Rejected'
    obj.save()
    return view_application(request)

def view_applicationstatus(request):
    ss=request.session["u_id"]
    obj = Application.objects.filter(user_id=ss)
    context = {
        'x': obj
    }
    return render(request, 'application/applicationstatus_view.html',context)

def approved_application(request):
    ss=request.session["u_id"]
    obj=Application.objects.filter(user_id=ss)
    context={
        'x':obj
    }
    return render(request, 'application/view_approved_application.html',context)
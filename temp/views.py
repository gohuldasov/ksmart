from django.shortcuts import render
from feedback.models import Feedback
from temp.models import Contact
import datetime

# Create your views here.

def admin(request):
    return render(request,'temp/admin.html')

def authority(request):

    return render(request,'temp/authority.html')

def pubic(request):
    # ss = request.session["u_id"]
    if request.method == 'POST':
        obj = Contact()
        obj.firstname = request.POST.get('firstname')
        obj.lastname = request.POST.get('lastname')
        obj.content = request.POST.get('message')
        obj.email = request.POST.get('email')
        obj.date = datetime.datetime.now()
        obj.user_id = 1
        obj.save()
    return render(request,'temp/index.html')

def user(request):
    ss = request.session["u_id"]
    if request.method=='POST':
        obj=Feedback()
        obj.first_name = request.POST.get('first-name')
        obj.last_name = request.POST.get('last-name')
        obj.satisfy = request.POST.get('satisfy')
        obj.email = request.POST.get('email')
        obj.feedback = request.POST.get('message')
        obj.date = datetime.datetime.now()
        obj.user_id = ss
        obj.save()
    return render(request,'temp/user.html')

def certificateform(request):
    return render(request,'temp/certificateform.html')

def loginpage(request):
    return render(request,'temp/loginpage.html')

def birth(request):
    return render(request,'temp/birth.html')

def marriage(request):
    return render(request,'temp/marriage.html')

def death(request):
    return render(request,'temp/death.html')

def sample(request):
    return render(request,'temp/sample.html')

def authoritydemo(request):
    return render(request,'temp/authoritydemo.html')

def publicdemo(request):
    return render(request,'temp/publicdemo.html')

def admindemo(request):
    return render(request,'temp/admindemo.html')

def contact(request):
    obj = Contact.objects.all()
    context = {
        'x': obj
    }
    return render(request,'temp/contact.html',context)


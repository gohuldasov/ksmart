from django.core.files.storage import FileSystemStorage
from django.shortcuts import render
from django.http import HttpResponseRedirect
from login.models import Login
from user.models import User
# Create your views here.

# def reg_user(request):
#     if request.method=='POST':
#         obj=User()
#         obj.username=request.POST.get('username')
#         obj.password=request.POST.get('password')
#         obj.photo=request.POST.get('photo')
#         obj.age=request.POST.get('age')
#         obj.gender=request.POST.get('gen')
#         obj.address=request.POST.get('add')
#         obj.dob=request.POST.get('dob')
#         obj.pin=request.POST.get('pin')
#         obj.phone_no_field=request.POST.get('phone_no')
#         obj.name = request.POST.get('name')
#         obj.save()
#
#         ob = Login()
#         ob.username = obj.username
#         ob.password = obj.password
#         ob.type = 'user'
#         ob.u_id = obj.user_id
#         ob.save()
#
#     return render(request, 'user/userreg.html')


def reg_user(request):
    if request.method=='POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirmpassword = request.POST.get('confirmpassword')
        if User.objects.filter(username=username).exists():
            message = "username is already exists...,Please try again"
            context = {
                'msg': message
            }
            return render(request, 'user/userreg.html', context)
        elif password == confirmpassword:
            obj = User()
            obj.username = request.POST.get('username')
            obj.password = request.POST.get('password')
            # obj.photo = request.POST.get('photo')
            myfile=request.FILES['photo']
            fs=FileSystemStorage()
            filename=fs.save(myfile.name,myfile)
            obj.photo=myfile.name
            obj.age = request.POST.get('age')
            obj.gender = request.POST.get('gen')
            obj.address = request.POST.get('add')
            obj.dob = request.POST.get('dob')
            obj.pin = request.POST.get('pin')
            obj.phone_no_field = request.POST.get('phone_no')
            obj.name = request.POST.get('name')
            obj.email=request.POST.get('em')
            # obj.confirmpassword=request.POST.get('confirmpassword')
            obj.save()

            ob = Login()
            ob.username = obj.username
            ob.password = obj.password
            ob.type = 'user'
            ob.u_id = obj.user_id
            ob.save()
            message = "You  registered successfully"
            context = {
                'msg': message
            }
            return render(request, 'user/userreg.html', context)
        else:
            message = 'Password and confirm password is missmatch....'
            context = {
                'msg': message
            }

            return render(request, 'user/userreg.html', context)

    return render(request ,'user/userreg.html')


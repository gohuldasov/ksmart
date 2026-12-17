from django.shortcuts import render
from authority.models import Authority
from login.models import Login
# Create your views here.


# def reg_authority(request):
#     if request.method=='POST':
#         obj=Authority()
#         obj.name=request.POST.get('name')
#         obj.place=request.POST.get('place')
#         obj.phone=request.POST.get('phone')
#         obj.username=request.POST.get('username')
#         obj.password=request.POST.get('password')
#         obj.status='pending'
#         obj.save()
#     return render(request, 'authority/authority_reg.html')

def reg_authority(request):
    if request.method=='POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirmpassword = request.POST.get('confirmpassword')
        if Login.objects.filter(username=username).exists():
            message = "username is already exists...,Please try again"
            context = {
                'msg': message
            }
            return render(request, 'authority/authority_reg.html', context)
        elif password == confirmpassword:
            obj = Authority()
            obj.username = request.POST.get('username')
            obj.password = request.POST.get('password')
            obj.name = request.POST.get('name')
            obj.place=request.POST.get('place')
            obj.phone=request.POST.get('phone')
            obj.username=request.POST.get('username')
            obj.district=request.POST.get('d')
            obj.password=request.POST.get('password')
            obj.email=request.POST.get('em')
            obj.status='pending'
            obj.save()

            # ob = Login()
            # ob.username = obj.username
            # ob.password = obj.password
            # ob.type = 'authority'
            # ob.u_id = obj.authority_id
            # ob.save()
            ob = Login()
            ob.username = obj.username
            ob.password = obj.password
            ob.type = 'authority'
            ob.u_id = obj.authority_id
            ob.save()
            message = "You  registered successfully"
            context = {
                'msg': message
            }
            return render(request, 'authority/authority_reg.html', context)
        else:
            message = 'Password and confirm password is missmatch....'
            context = {
                'msg': message
            }

            return render(request, 'authority/authority_reg.html', context)

    return render(request ,'authority/authority_reg.html')






def view_authority(request):
    obj = Authority.objects.all()
    context = {
        'x': obj
    }
    return render(request, 'authority/authority_view.html',context)


def apprv(request,idd):
    obj=Authority.objects.get(authority_id=idd)
    obj.status='Approved'
    obj.save()
    import smtplib
    try:
        ob = Authority.objects.get(authority_id=obj.authority_id)
        email = "projectmailbg@gmail.com"
        sub = "Ksmart Regitration"
        msg = "Hi," + ob.name + " ,your registration has been approved"
        text = f'subject : {sub} \n\n{msg}'
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(email, 'iqjjrhsyerovorav')
        server.sendmail(email, str(ob.username), text)
    except:
        pass

    return view_authority(request)

def reject(request,idd):
    obj=Authority.objects.get(authority_id=idd)
    obj.status='Rejected'
    obj.save()
    import smtplib
    try:
        ob = Authority.objects.get(authority_id=obj.authority_id)
        email = "projectmailbg@gmail.com"
        sub = "Ksmart Regitration"
        msg = "Hi," + ob.name + " ,your registration has been rejected"
        text = f'subject : {sub} \n\n{msg}'
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(email, 'iqjjrhsyerovorav')
        server.sendmail(email, str(ob.username), text)
    except:
        pass
    return view_authority(request)

def view_authority_public(request):
    obj = Authority.objects.filter(status='Approved')
    context = {
        'x': obj
    }
    return render(request, 'authority/authority_view_public.html',context)

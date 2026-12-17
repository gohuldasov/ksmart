from django.http import HttpResponseRedirect
from django.shortcuts import render
from login.models import Login
from authority.models import Authority
# Create your views here.

def login(request):
    # def lo(request):
    if request.method == 'POST':
        user_name = request.POST.get("un")
        password = request.POST.get("ps")
        obj = Login.objects.filter(username=user_name, password=password)
        type = ""
        for ob in obj:
            type = ob.type
            uid = ob.u_id
            if type == "admin":
                request.session["u_id"] = uid
                return HttpResponseRedirect('/temp/admin/')
            elif type == "user":
                request.session["u_id"] = uid
                return HttpResponseRedirect('/temp/user/')
            elif type == "authority":
                uob=Authority.objects.get(authority_id=uid)
                if uob.status=='Approved':
                    request.session["u_id"] = uid
                    return HttpResponseRedirect('/temp/authority/')
                else:
                    objlist = "Your registration is pending"
                    context = {
                        "msg": objlist,
                    }
            else:
                objlist = "incorrect user name or password.......please try again"
                context = {
                    "msg": objlist,
                }

            return render(request, 'login/login.html', context)
    return render(request, 'login/login.html')


import smtplib
from user.models import User
def forget_password(request):
    email = "projectmailbg@gmail.com"
    if request.method=="POST":
        uname=request.POST.get('mail')
        if Login.objects.filter(username=uname).exists():
            ob=Login.objects.get(username=uname)
            pwd=ob.password
            if ob.type=='user':
                uob=User.objects.get(user_id=ob.u_id)
                em=uob.email
            elif ob.type=='authority':
                uob=Authority.objects.get(authority_id=ob.u_id)
                em=uob.email
            else:
                em=''
            try:
                sub = "Forget Password"
                msg = 'Username:'+uname+'& Password: '+pwd
                text = f'subject :{sub}\n\n{msg}'
                server = smtplib.SMTP("smtp.gmail.com", 587)
                server.starttls()
                server.login(email, 'iqjjrhsyerovorav')
                server.sendmail(email, str(em), text)
            except:
                message = "Invalid Email or network connection disabled"
                context = {
                    'msg': message
                }
                return render(request, 'login/forget_pwd.html', context)
        else:
            message="Invalid Username"
            context={
                'msg':message
            }
            return render(request, 'login/forget_pwd.html',context)
    return render(request,'login/forget_pwd.html')

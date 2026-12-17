from django.shortcuts import render
from complaint.models import Complaint
import datetime
# Create your views here.

def post_complaint(request):
    ss=request.session["u_id"]
    if request.method=='POST':
        obj=Complaint()
        obj.complaint=request.POST.get('complaint')
        obj.user_id=ss
        obj.replay='pending'
        obj.date=datetime.datetime.today()
        obj.replaydate=datetime.datetime.today()
        obj.save()
    return render(request, 'complaint/complaint.html')

def view_complaint(request):
    obj = Complaint.objects.all()
    context = {
        'x' : obj
    }
    return render(request, 'complaint/complaint_view.html',context)

def view_complaint_authority(request):
    obj = Complaint.objects.all()
    context = {
        'x' : obj
    }
    return render(request, 'complaint/view_authority.html',context)



def post_reply(request,idd):
    if request.method=='POST':
        obj=Complaint.objects.get(complaint_id=idd)
        obj.replay=request.POST.get('rp')
        obj.replaydate=datetime.datetime.now()
        obj.save()
        return view_complaint(request)
    return render(request, 'complaint/post_reply.html')



def view_reply(request):
    obj = Complaint.objects.all()
    context = {
        'x' : obj
    }
    return render(request, 'complaint/view_reply.html',context)

def view_reply_user(request):
    obj = Complaint.objects.all()
    context = {
        'x' : obj
    }
    return render(request, 'complaint/view_reply_user.html',context)









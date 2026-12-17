from django.shortcuts import render
from payment.models import Payment
from certificate.models import Incomecertificate
from certificate.models import Castecertificate
from certificate.models import Birthregistration
from certificate.models import Marriagenewregistration
from certificate.models import Deathregistration
# Create your views here.

def post_birthpayment(request,idd):
    ss=request.session["u_id"]
    if request.method=='POST':
        obj=Payment()
        obj.bank_name=request.POST.get('bankname')
        obj.ifsc_code=request.POST.get('ifsc')
        obj.account_no=request.POST.get('account_no')
        obj.amount='25'
        obj.birth_id=idd
        obj.marriage_id=1
        obj.death_id=1
        obj.income_id=1
        obj.caste_id=1
        obj.type='birth'
        obj.user_id=ss
        obj.pay_status='paid'
        obj.save()
        # ob = Birthregistration.objects.get(birth_id=request.session['u_id'])
        ob = Birthregistration.objects.get(birth_id=idd)
        ob.pay_status = 'paid'
        ob.save()
    return render(request, 'payment/payment.html')

def post_marriagepayment(request,idd):
    ss=request.session["u_id"]
    if request.method=='POST':
        obj=Payment()
        obj.bank_name=request.POST.get('bankname')
        obj.ifsc_code=request.POST.get('ifsc')
        obj.account_no=request.POST.get('account_no')
        obj.amount='25'
        obj.birth_id=1
        obj.marriage_id=idd
        obj.death_id=1
        obj.income_id =1
        obj.caste_id =1
        obj.type='marriage'
        obj.user_id=ss
        obj.pay_status = 'paid'
        obj.save()
        ob = Marriagenewregistration.objects.get(marriage_id=request.session['u_id'])
        ob.pay_status = 'paid'
        ob.save()
    return render(request, 'payment/payment.html')

def post_deathpayment(request,idd):
    ss = request.session["u_id"]
    if request.method == 'POST':
        obj = Payment()
        obj.bank_name = request.POST.get('bankname')
        obj.ifsc_code = request.POST.get('ifsc')
        obj.account_no = request.POST.get('account_no')
        obj.amount = '25'
        obj.birth_id = 1
        obj.marriage_id = 1
        obj.death_id = idd
        obj.income_id = 1
        obj.caste_id = 1
        obj.type = 'marriage'
        obj.user_id = ss
        obj.pay_status = 'paid'
        obj.save()
        ob = Deathregistration.objects.get(death_id=request.session['u_id'])
        ob.pay_status = 'paid'
        ob.save()
    return render(request, 'payment/payment.html')

def post_incomepayment(request,idd):
    ss=request.session["u_id"]
    if request.method=='POST':
        obj=Payment()
        obj.bank_name=request.POST.get('bankname')
        obj.ifsc_code=request.POST.get('ifsc')
        obj.account_no=request.POST.get('account_no')
        obj.amount='25'
        obj.birth_id=1
        obj.marriage_id=1
        obj.death_id=1
        obj.income_id =idd
        obj.caste_id =1
        obj.type='income'
        obj.user_id=ss
        obj.pay_status = 'paid'
        obj.save()
        ob=Incomecertificate.objects.get(income_id=request.session['u_id'])
        ob.pay_status='paid'
        ob.save()
    return render(request, 'payment/payment.html')

def post_castepayment(request,idd):
    ss=request.session["u_id"]
    if request.method=='POST':
        obj=Payment()
        obj.bank_name=request.POST.get('bankname')
        obj.ifsc_code=request.POST.get('ifsc')
        obj.account_no=request.POST.get('account_no')
        obj.amount='25'
        obj.birth_id=1
        obj.marriage_id=1
        obj.death_id=1
        obj.income_id =1
        obj.caste_id =idd
        obj.type='caste'
        obj.user_id=ss
        obj.pay_status = 'paid'
        obj.save()
        ob = Castecertificate.objects.get(caste_id=request.session['u_id'])
        ob.pay_status = 'paid'
        ob.save()
    return render(request, 'payment/payment.html')



def view_payment(request):
    obj = Payment.objects.all()
    context = {
        'x' : obj
    }
    return render(request, 'payment/payment_view.html',context)


def view_payment_admin(request):
    obj = Payment.objects.all()
    context = {
        'x' : obj
    }
    return render(request, 'payment/payment_view_Admin.html',context)

from django.shortcuts import render
from certificate.models import Certificate
from certificate.models import Birthregistration
from certificate.models import Marriagenewregistration
from certificate.models import Deathregistration
from certificate.models import Incomecertificate
from certificate.models import Castecertificate
from django.core.files.storage import FileSystemStorage
from django.http import JsonResponse, HttpResponse
from payment.models import Payment
from django.http import HttpResponse
from ksmart import settings
# from work.models import Work
import hashlib
import boto3
import io
from botocore.exceptions import ClientError

from certificate.models import FileHash
from cryptography.fernet import Fernet


from certificate.models import Bchain
from django.db.models import Max
from django.http import HttpResponse
# Create your views here.
import hashlib
import pyaes
import base64
from datetime import datetime
from bchain.views import genblock
# Create your views here.

def post_birthcertificate(request):
    ss = request.session["u_id"]
    if request.method == 'POST':
        obj = Birthregistration()
        obj.name = request.POST.get('name')
        obj.gender = request.POST.get('gen')
        obj.dob = request.POST.get('dob')
        obj.type = 'exist'
        obj.placeofbirth = request.POST.get('place')
        obj.mothername = request.POST.get('nameofmother')
        obj.fathername = request.POST.get('nameoffather')
        obj.district = request.POST.get('district')
        myfile = request.FILES['brr']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.hospitalcertificate = myfile.name
        obj.address = request.POST.get('address')
        # obj.parentsidproof = request.POST.get('identity')
        myfile = request.FILES['identity']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.parentsidproof = myfile.name
        obj.localbodytype = request.POST.get('localbodytype')
        obj.localbody = request.POST.get('localbody')
        obj.email = request.POST.get('email')
        obj.user_id = ss
        obj.save()


    return render(request, 'certificate/birth_certificate.html')


def view_certificate(request):
    obj = Certificate.objects.all()
    context = {
        'x': obj
    }

    return render(request, 'certificate/certificate_view.html',context)

def view_certificate_user(request):
    obj = Certificate.objects.all()
    context = {
        'x': obj
    }

    return render(request, 'certificate/view_user.html',context)

def view_certificate_public(request):
    obj = Certificate.objects.all()
    context = {
        'x': obj
    }

    return render(request, 'certificate/viiew_public.html',context)


def post_certificate(request):
    if request.method=='POST':
        obj=Certificate()
        obj.category=request.POST.get('certificate')
        obj.save()

    return render(request, 'certificate/certificatecategory.html')

def issue_certificate(request):
    return render(request, 'certificate/certificateissue.html')


# def post_birthcertificate(request):
#     ss = request.session["u_id"]
#     if request.method == 'POST':
#         obj = Birthregistration()
#         obj.name = request.POST.get('name')
#         obj.gender = request.POST.get('gen')
#         obj.dob = request.POST.get('dob')
#         obj.type = 'exist'
#         obj.placeofbirth = request.POST.get('place')
#         obj.mothername = request.POST.get('nameofmother')
#         obj.fathername = request.POST.get('nameoffather')
#         obj.district = request.POST.get('district')
#         obj.address = request.POST.get('address')
#         # obj.parentsidproof = request.POST.get('identity')
#         myfile = request.FILES['identity']
#         fs = FileSystemStorage()
#         filename = fs.save(myfile.name, myfile)
#         obj.parentsidproof = myfile.name
#         obj.localbodytype = request.POST.get('localbodytype')
#         obj.localbody = request.POST.get('localbody')
#         obj.email = request.POST.get('email')
#         obj.user_id = ss
#         obj.save()
#     return render(request, 'certificate/birth_certificate.html')





def get_birth(request):
    nm=request.GET.get('nm')
    obj=Birthregistration.objects.filter(name=nm)
    if len(obj)>0:
        data={
            'found':'found',
            'name':obj[0].name,
            'dateofbirth': obj[0].dob,
            'placeofbirth': obj[0].placeofbirth,
            'mothername': obj[0].mothername,
            'fathername': obj[0].fathername,
            'district': obj[0].district,
            'address': obj[0].address,
            'parentsidproof': obj[0].parentsidproof,
            'localbody': obj[0].localbody,
            'localbodytype': obj[0].localbodytype,
            'email': obj[0].email,

        }
    else:
        data={
            'found':'not found'
        }
    return JsonResponse(data)

 # if request.method=='POST':
 #        uname=request.POST.get('email')
 #        if Birthregistration.objects.filter(email=uname).exists():
 #            ms="certificate already exist"
 #        else:
# def postbirthnewreg(request):
#     ss=request.session["u_id"]
#     if request.method=='POST':
#         obj=Birthregistration()
#         obj.name = request.POST.get('name')
#         obj.gender = request.POST.get('gen')
#         obj.dob = request.POST.get('dob')
#         obj.type='newreg'
#         obj.placeofbirth = request.POST.get('place')
#         obj.mothername = request.POST.get('nameofmother')
#         obj.fathername = request.POST.get('nameoffather')
#         obj.district = request.POST.get('district')
#         obj.address = request.POST.get('address')
#         # obj.parentsidproof = request.POST.get('identity')
#         myfile=request.FILES['identity']
#         fs=FileSystemStorage()
#         filename=fs.save(myfile.name,myfile)
#         obj.parentsidproof=myfile.name
#         obj.localbodytype=request.POST.get('localbodytype')
#         obj.localbody=request.POST.get('localbody')
#         obj.email = request.POST.get('email')
#         obj.user_id=ss
#         obj.uploadcertificate='pending'
#         obj.save()
#         message = "You  registered successfully"
#         context = {
#             'msg': message
#         }
#         return render(request, 'certificate/birthnewreg.html', context)
#
#     return render(request, 'certificate/birthnewreg.html')


from django.shortcuts import render, redirect
from django.core.files.storage import FileSystemStorage
from .models import Birthregistration


def postbirthnewreg(request):
    ss = request.session["u_id"]

    if request.method == 'POST':
        # Check if the user has already applied
        existing_record = Birthregistration.objects.filter(user_id=ss).first()
        if existing_record:
            message = "You have already applied for a birth certificate."
            context = {
                'msg': message
            }
            return render(request, 'certificate/birthnewreg.html', context)

        # Proceed with creating a new registration
        obj = Birthregistration()
        obj.name = request.POST.get('name')
        obj.gender = request.POST.get('gen')
        obj.dob = request.POST.get('dob')
        obj.type = 'newreg'
        obj.placeofbirth = request.POST.get('place')
        obj.mothername = request.POST.get('nameofmother')
        obj.fathername = request.POST.get('nameoffather')
        obj.district = request.POST.get('district')
        obj.address = request.POST.get('address')

        myfile = request.FILES['identity']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.parentsidproof = filename

        myfile = request.FILES['br']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.hospitalcertificate = filename
        obj.localbodytype = request.POST.get('localbodytype')
        obj.localbody = request.POST.get('localbody')
        obj.email = request.POST.get('email')
        obj.user_id = ss
        obj.uploadcertificate = 'pending'
        obj.save()

        imgpath = str(settings.BASE_DIR) + str(settings.STATIC_URL) + filename
        key = Fernet.generate_key()
        # string the key in a file
        with open(imgpath, 'wb') as filekey:
            filekey.write(key)

        with open(imgpath, 'rb') as filekey:
            key = filekey.read()

        fernet = Fernet(key)

        # opening the original file to encrypt
        with open(imgpath, 'rb') as file:
            original = file.read()

        # encrypting the file
        encrypted = fernet.encrypt(original)
        # opening the file in write mode and
        # writing the encrypted data
        with open(imgpath, 'wb') as encrypted_file:
            encrypted_file.write(encrypted)

        fernet = Fernet(key)

        # opening the encrypted file
        with open(imgpath, 'rb') as enc_file:
            encrypted = enc_file.read()
        decrypted = fernet.decrypt(encrypted)

        # opening the file in write mode and
        # writing the decrypted data
        with open(imgpath, 'wb') as dec_file:
            dec_file.write(decrypted)

        hasher = hashlib.md5()
        with open(imgpath, 'rb') as afile:
            buf = afile.read()
            hasher.update(buf)
        print(hasher.hexdigest())
        s = hasher.hexdigest()

        hv = FileHash.objects.filter(hash=s)
        if len(hv) > 0:
            return HttpResponse("file already uploaded")
        else:

            obhash = FileHash()
            obhash.hash = s
            obhash.save()

            s3_client = boto3.client('s3', region_name='ap-south-1', aws_access_key_id='', aws_secret_access_key='')

            file_binary = open(imgpath, "rb").read()
            file_as_binary = io.BytesIO(file_binary)
            key = filename
            bucket = "diglibbg"

            try:
                s3_client.upload_fileobj(file_as_binary, bucket, key)
            except ClientError as e:
                print(e)

        message = "You registered successfully"
        context = {
            'msg': message
        }
        return render(request, 'certificate/birthnewreg.html', context)

    return render(request, 'certificate/birthnewreg.html')


def post_birthcorrectionsearch(request):
    obk=""
    ss = request.session["u_id"]
    obj = Birthregistration.objects.get(user_id=ss)
    context = {
        'x': obj
    }
    if request.method == 'POST':
        obj = Birthregistration.objects.get(user_id=ss)
        obj.name = request.POST.get('name')
        obj.gender = request.POST.get('gen')
        obj.dob = request.POST.get('dob')
        obj.type = 'update'
        obj.placeofbirth = request.POST.get('place')
        obj.mothername = request.POST.get('nameofmother')
        obj.fathername = request.POST.get('nameoffather')
        obj.district = request.POST.get('district')
        obj.address = request.POST.get('address')
        # obj.parentsidproof = request.POST.get('identity')
        myfile = request.FILES['identity']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.parentsidproof = myfile.name
        myfile = request.FILES['brr']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.hospitalcertificate = myfile.name
        obj.localbodytype = request.POST.get('localbodytype')
        obj.localbody = request.POST.get('localbody')
        obj.email = request.POST.get('email')
        obj.user_id = ss
        obj.save()
        obk = "Updated successfully"
        context = {
            'msg': obk
        }

    return render(request, 'certificate/birthcorrectionsearch.html',context)
from authority.models import Authority


def view_birthnewregistration(request):
    ss=request.session["u_id"]
    pp = Authority.objects.get(authority_id=ss)
    obj = Birthregistration.objects.filter(district__contains=pp.district)
    context = {
        'x': obj,
    }
    return render(request, 'certificate/birth_certificate_view.html', context)


# def view_birthnewregistration(request):
#     authority_id = request.session.get('authority_id')
#     if authority_id:
#         try:
#             pp = Authority.objects.get(id=authority_id)
#         except Authority.DoesNotExist:
#             pp = None
#         if pp:
#             obj = Birthregistration.objects.filter(district=pp.district)
#         else:
#             obj = Birthregistration.objects.none()
#     else:
#         obj = Birthregistration.objects.none()
#     context = {
#         'x': obj,
#     }
#     return render(request, 'certificate/birth_certificate_view.html', context)

def view_birthstatus(request):
    ss=request.session["u_id"]
    obj = Birthregistration.objects.filter(user_id=ss)
    context = {
        'x': obj
    }

    return render(request, 'certificate/birthcertificatestatus.html',context)


# def postmarriagenewreg(request):
#     ss = request.session["u_id"]
#     if request.method=='POST':
#         obj=Marriagenewregistration()
#         obj.husname = request.POST.get('husname')
#         obj.wifename = request.POST.get('wifename')
#         obj.type = 'newreg'
#         obj.husnationality = request.POST.get('husnationality')
#         obj.wifenationality = request.POST.get('wifenationality')
#         obj.husdob = request.POST.get('husdob')
#         obj.wifedob = request.POST.get('wifedob')
#         obj.husoccupation = request.POST.get('husoccupation')
#         obj.wifeoccupation = request.POST.get('wifeoccupation')
#         obj.husaddress = request.POST.get('husaddress')
#         obj.wifeadress = request.POST.get('wifeaddress')
#         obj.husfather = request.POST.get('husfather')
#         obj.wifefather = request.POST.get('wifefather')
#         obj.husmother = request.POST.get('husmother')
#         obj.wifemother = request.POST.get('wifemother')
#         # obj.huspic = request.POST.get('huspic')
#         myfile = request.FILES['huspic']
#         fs = FileSystemStorage()
#         filename = fs.save(myfile.name, myfile)
#         obj.huspic = myfile.name
#         # obj.wifepic = request.POST.get('wifepic')
#         myfile = request.FILES['wifepic']
#         fs = FileSystemStorage()
#         filename = fs.save(myfile.name, myfile)
#         obj.wifepic = myfile.name
#         # obj.husidproof = request.POST.get('husid')
#         myfile = request.FILES['husid']
#         fs = FileSystemStorage()
#         filename = fs.save(myfile.name, myfile)
#         obj.husidproof = myfile.name
#         # obj.wifeidproof = request.POST.get('wifeid')
#         myfile = request.FILES['wifeid']
#         fs = FileSystemStorage()
#         filename = fs.save(myfile.name, myfile)
#         obj.wifeidproof = myfile.name
#         obj.marriagedate = request.POST.get('marriagedate')
#         # obj.marriagepic = request.POST.get('mrgpic')
#         myfile = request.FILES['mrgpic']
#         fs = FileSystemStorage()
#         filename = fs.save(myfile.name, myfile)
#         obj.marriagepic = myfile.name
#         obj.district = request.POST.get('district')
#         obj.localbody = request.POST.get('localbody')
#         obj.localbodytype = request.POST.get('localbodytype')
#         obj.email = request.POST.get('email')
#         obj.status='pending'
#         obj.user_id = ss
#         obj.save()
#         message = "You registered successfully"
#         context = {
#             'msg': message
#         }
#         return render(request, 'certificate/marriagenewcertificate.html', context)
#
#
#     return render(request, 'certificate/marriagenewcertificate.html')
#


from django.shortcuts import render
from django.core.files.storage import FileSystemStorage
from .models import Marriagenewregistration


def postmarriagenewreg(request):
    ss = request.session["u_id"]

    if request.method == 'POST':
        # Check if the user has already applied for a marriage certificate
        existing_application = Marriagenewregistration.objects.filter(user_id=ss, type='newreg').exists()

        if existing_application:
            message = "You have already applied for a marriage certificate."
            context = {
                'msg': message
            }
            return render(request, 'certificate/marriagenewcertificate.html', context)

        # If not already applied, proceed with the registration
        obj = Marriagenewregistration()
        obj.husname = request.POST.get('husname')
        obj.wifename = request.POST.get('wifename')
        obj.type = 'newreg'
        obj.husnationality = request.POST.get('husnationality')
        obj.wifenationality = request.POST.get('wifenationality')
        obj.husdob = request.POST.get('husdob')
        obj.wifedob = request.POST.get('wifedob')
        obj.husoccupation = request.POST.get('husoccupation')
        obj.wifeoccupation = request.POST.get('wifeoccupation')
        obj.husaddress = request.POST.get('husaddress')
        obj.wifeadress = request.POST.get('wifeaddress')
        obj.husfather = request.POST.get('husfather')
        obj.wifefather = request.POST.get('wifefather')
        obj.husmother = request.POST.get('husmother')
        obj.wifemother = request.POST.get('wifemother')

        # Save files for husband's picture
        myfile = request.FILES['huspic']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.huspic = myfile.name
        genblock(request, obj.huspic)
        # Save files for wife's picture
        myfile = request.FILES['wifepic']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.wifepic = myfile.name
        genblock(request, obj.wifepic)
        # Save files for husband's ID proof
        myfile = request.FILES['husid']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.husidproof = myfile.name
        genblock(request, obj.husidproof)
        # Save files for wife's ID proof
        myfile = request.FILES['wifeid']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.wifeidproof = myfile.name
        genblock(request, obj.wifeidproof)
        # Save files for marriage picture
        myfile = request.FILES['mrgpic']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.marriagepic =myfile.name
        genblock(request, obj.marriagepic)
        obj.marriagedate = request.POST.get('marriagedate')
        obj.district = request.POST.get('district')
        obj.localbody = request.POST.get('localbody')
        obj.localbodytype = request.POST.get('localbodytype')
        obj.email = request.POST.get('email')
        obj.status = 'pending'
        obj.user_id = ss
        obj.save()

        message = "You registered successfully"
        context = {
            'msg': message
        }
        return render(request, 'certificate/marriagenewcertificate.html', context)

    # Handle GET request if necessary (optional)
    return render(request, 'certificate/marriagenewcertificate.html')


def post_marriagecertificate(request):
    if request.method == 'POST':
        obj = Marriagenewregistration()
        obj.husname = request.POST.get('husname')
        obj.type = 'exist'
        obj.wifename = request.POST.get('wifename')
        obj.husnationality = request.POST.get('husnationality')
        obj.wifenationality = request.POST.get('wifenationality')
        obj.husoccupation = request.POST.get('husoccupation')
        obj.wifeoccupation = request.POST.get('wifeoccupation')
        obj.localbodytype=request.POST.get('localbodytype')
        obj.marriagedate=request.POST.get('marriagedate')
        obj.district=request.POST.get('district')
        obj.localbody=request.POST.get('localbody')
        obj.email=request.POST.get('email')
        obj.save()
    return render(request, 'certificate/marriagecertificate.html')

def get_marriage(request):
    nm=request.GET.get('nm')
    obj=Marriagenewregistration.objects.filter(husname=nm)
    if len(obj) > 0:
        data = {
            'found': 'found',
            'husname': obj[0].husname,
            'wifename': obj[0].wifename,
            'husnationality': obj[0].husnationality,
            'wifenationality': obj[0].wifenationality,
            'husdob': obj[0].husdob,
            'wifedob': obj[0].wifedob,
            'husoccupation': obj[0].husoccupation,
            'wifeoccupation': obj[0].wifeoccupation,
            'husaddress': obj[0].husaddress,
            'wifeaddress': obj[0].wifeadress,
            'husfather': obj[0].husfather,
            'wifefather': obj[0].wifefather,
            'husmother': obj[0].husmother,
            'wifemother': obj[0].wifemother,
            'huspic': obj[0].huspic,
            'wifepic': obj[0].wifepic,
            'husid': obj[0].husidproof,
            'wifeid': obj[0].wifeidproof,
            'marriagedate': obj[0].marriagedate,
            'mrgpic': obj[0].marriagepic,
            'district': obj[0].district,
            'localbodytype': obj[0].localbodytype,
            'localbody': obj[0].localbody,
            'email': obj[0].email,



        }
    else:
        data = {
            'found': 'not found'
        }
    return JsonResponse(data)


def post_marriagecorrectionsearch(request):
    obk = ""
    ss = request.session["u_id"]
    obj = Marriagenewregistration.objects.get(user_id=ss)
    context = {
        'x': obj
    }
    if request.method=='POST':
        obj=Marriagenewregistration()
        obj.husname = request.POST.get('husname')
        obj.wifename = request.POST.get('wifename')
        obj.type = 'update'
        obj.husnationality = request.POST.get('husnationality')
        obj.wifenationality = request.POST.get('wifenationality')
        obj.husdob = request.POST.get('husdob')
        obj.wifedob = request.POST.get('wifedob')
        obj.husoccupation = request.POST.get('husoccupation')
        obj.wifeoccupation = request.POST.get('wifeoccupation')
        obj.husaddress = request.POST.get('husaddress')
        obj.wifeadress = request.POST.get('wifeaddress')
        obj.husfather = request.POST.get('husfather')
        obj.wifefather = request.POST.get('wifefather')
        obj.husmother = request.POST.get('husmother')
        obj.wifemother = request.POST.get('wifemother')
        # obj.huspic = request.POST.get('huspic')
        myfile = request.FILES['huspic']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.huspic = myfile.name
        # obj.wifepic = request.POST.get('wifepic')
        myfile = request.FILES['wifepic']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.wifepic = myfile.name
        # obj.husidproof = request.POST.get('husid')
        myfile = request.FILES['husid']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.husidproof = myfile.name
        # obj.wifeidproof = request.POST.get('wifeid')
        myfile = request.FILES['wifeid']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.wifeidproof = myfile.name
        obj.marriagedate = request.POST.get('marriagedate')
        # obj.marriagepic = request.POST.get('mrgpic')
        myfile = request.FILES['mrgpic']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.marriagepic = myfile.name
        obj.district = request.POST.get('district')
        obj.localbody = request.POST.get('localbody')
        obj.localbodytype = request.POST.get('localbodytype')
        obj.email = request.POST.get('email')
        obj.status='pending'
        obj.user_id = ss
        obj.save()
        obk = "Updated successfully"
        context = {
            'msg': obk
        }



    return render(request, 'certificate/marriagecorrectionsearch.html',context)



def view_marriagenewreg(request):
    ss = request.session["u_id"]
    pp = Authority.objects.get(authority_id=ss)
    obj = Marriagenewregistration.objects.filter(district__contains=pp.district)
    context = {
        'x': obj
    }

    return render(request, 'certificate/marriagecertificateview.html',context)

def view_marriagestatus(request):
    ss = request.session["u_id"]
    obj = Marriagenewregistration.objects.filter(user_id=ss)
    context = {
        'x': obj
    }

    return render(request, 'certificate/marriagecertificatestatus.html',context)




# def post_deathnewreg(request):
#     ss = request.session["u_id"]
#     if request.method=='POST':
#         obj=Deathregistration()
#         obj.deceasedname = request.POST.get('name')
#         obj.dateofdeath = request.POST.get('dod')
#         obj.gender = request.POST.get('gen')
#         obj.age = request.POST.get('age')
#         obj.type = 'newreg'
#         obj.address = request.POST.get('address')
#         obj.father_huband_name = request.POST.get('fhname')
#         obj.mother_wife_name = request.POST.get('mwname')
#         obj.placeofdeath = request.POST.get('place')
#         # obj.medicalcertificate = request.POST.get('medical')
#         myfile = request.FILES['medical']
#         fs = FileSystemStorage()
#         filename = fs.save(myfile.name, myfile)
#         obj.medicalcertificate = myfile.name
#         obj.district = request.POST.get('district')
#         obj.localbodytype = request.POST.get('localbodytype')
#         obj.localbody = request.POST.get('localbody')
#         obj.email = request.POST.get('email')
#         obj.user_id = ss
#         obj.save()
#         message = "You  registered successfully"
#         context = {
#             'msg': message
#         }
#         return render(request, 'certificate/deathnewreg.html', context)
#
#     return render(request, 'certificate/deathnewreg.html')



from django.shortcuts import render
from django.core.files.storage import FileSystemStorage
from .models import Deathregistration

def post_deathnewreg(request):
    ss = request.session["u_id"]

    if request.method == 'POST':
        # Check if the user has already applied for a death certificate
        existing_application = Deathregistration.objects.filter(user_id=ss, type='newreg').exists()

        if existing_application:
            message = "You have already applied for a death certificate."
            context = {
                'msg': message
            }
            return render(request, 'certificate/deathnewreg.html', context)

        # If not already applied, proceed with the registration
        obj = Deathregistration()
        obj.deceasedname = request.POST.get('name')
        obj.dateofdeath = request.POST.get('dod')
        obj.gender = request.POST.get('gen')
        obj.age = request.POST.get('age')
        obj.type = 'newreg'
        obj.address = request.POST.get('address')
        obj.father_huband_name = request.POST.get('fhname')
        obj.mother_wife_name = request.POST.get('mwname')
        obj.placeofdeath = request.POST.get('place')

        # Save the medical certificate file
        myfile = request.FILES['medical']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.medicalcertificate = myfile.name

        obj.district = request.POST.get('district')
        obj.localbodytype = request.POST.get('localbodytype')
        obj.localbody = request.POST.get('localbody')
        obj.email = request.POST.get('email')
        obj.user_id = ss
        obj.save()

        message = "You registered successfully"
        context = {
            'msg': message
        }
        return render(request, 'certificate/deathnewreg.html', context)

    # Handle GET request if necessary (optional)
    return render(request, 'certificate/deathnewreg.html')


def post_deathcertificate(request):
    if request.method == 'POST':
        obj = Deathregistration()
        obj.deceasedname = request.POST.get('deceasedname')
        obj.type = 'exist'
        obj.dateofdeath = request.POST.get('dateofdeath')
        obj.gender = request.POST.get('gender')
        obj.district = request.POST.get('district')
        obj.localbodytype = request.POST.get('localbodytype')
        obj.localbody = request.POST.get('localbody')
        obj.save()

    return render(request, 'certificate/deathcertificate.html')

def get_death(request):
    nm=request.GET.get('nm')
    obj=Deathregistration.objects.filter(name=nm)
    if len(obj)>0:
        data={
            'found':'found',
            'deceasedname': obj[0].deceasedname,
            'dateofdeath':obj[0].dateofdeath,
            'gender': obj[0].gender,
            'age': obj[0].age,
            'address': obj[0].address,
            'father_huband_name': obj[0].father_huband_name,
            'mwname': obj[0].mother_wife_name,
            'place': obj[0].placeofdeath,
            'medical': obj[0].medicalcertificate,
            'district': obj[0].district,
            'localbodytype': obj[0].localbodytype,
            'localbody': obj[0].localbody,
            'email': obj[0].email,

        }
    else:
        data={
            'found':'not found'
        }
    return JsonResponse(data)


def post_deathcorrectionsearch(request):
    obk = ""
    ss = request.session["u_id"]
    obj = Deathregistration.objects.get(user_id=ss)
    context = {
        'x': obj
    }
    if request.method == 'POST':
        obj = Deathregistration.objects.get(user_id=ss)
        obj.deceasedname = request.POST.get('name')
        obj.dateofdeath = request.POST.get('dod')
        obj.gender = request.POST.get('gen')
        obj.age = request.POST.get('age')
        obj.type = 'update'
        obj.address = request.POST.get('address')
        obj.father_huband_name = request.POST.get('fhname')
        obj.mother_wife_name = request.POST.get('mwname')
        obj.placeofdeath = request.POST.get('place')
        # obj.medicalcertificate = request.POST.get('medical')
        myfile = request.FILES['medical']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.medicalcertificate = myfile.name
        obj.district = request.POST.get('district')
        obj.localbodytype = request.POST.get('localbodytype')
        obj.localbody = request.POST.get('localbody')
        obj.email = request.POST.get('email')
        obj.user_id = ss
        obj.save()
        obk = "Updated successfully"
        context = {
            'msg': obk
        }


    return render(request, 'certificate/deathcorrectionsearch.html',context)


def view_deathnewreg(request):
    ss = request.session["u_id"]
    pp = Authority.objects.get(authority_id=ss)
    obj = Deathregistration.objects.filter(district__contains=pp.district)
    context = {
        'x': obj
    }

    return render(request, 'certificate/deathcertificateview.html',context)

def view_deathstatus(request):
    ss = request.session["u_id"]
    obj = Deathregistration.objects.filter(user_id=ss)
    context = {
        'x': obj
    }

    return render(request, 'certificate/view_deathstatus.html',context)


def post_incomecertificate(request):
    ss = request.session["u_id"]
    if request.method == 'POST':
        obj = Incomecertificate()
        obj.name = request.POST.get('name')
        obj.gender = request.POST.get('gen')
        obj.age = request.POST.get('age')
        obj.fatherormother_name = request.POST.get('nameoffather/mother')
        obj.address = request.POST.get('address')
        obj.pincode = request.POST.get('pin')
        obj.village = request.POST.get('village')
        obj.localbody = request.POST.get('localbody')
        obj.taluk = request.POST.get('taluk')
        obj.district = request.POST.get('district')
        obj.adharno = request.POST.get('adhar')
        myfile = request.FILES['proof']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.id_proof = myfile.name
        myfile = request.FILES['photo']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.photo = myfile.name
        myfile = request.FILES['mmm']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.income_proof =myfile.name
        myfile = request.FILES['rationcard']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.rationcard = myfile.name
        myfile = request.FILES['landtax']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.landtax = myfile.name
        myfile = request.FILES['salary']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.salarycertificate = myfile.name
        # obj.id_proof = request.POST.get('proof')
        # obj.photo = request.POST.get('photo')
        # obj.income_proof = request.POST.get('mmm')
        # obj.rationcard = request.POST.get('rationcard')
        # obj.landtax = request.POST.get('landtax')
        # obj.salarycertificate = request.POST.get('salary')
        obj.email = request.POST.get('email')
        obj.pay_status='pending'
        obj.user_id = ss
        obj.save()
        message = "You  registered successfully"
        context = {
            'msg': message
        }
        return render(request, 'certificate/income.html', context)

    return render(request, 'certificate/income.html')







def view_incomecertificate(request):
    ss = request.session["u_id"]
    pp = Authority.objects.get(authority_id=ss)
    obj = Incomecertificate.objects.filter(district__contains=pp.district)
    context = {
        'x': obj
    }

    return render(request, 'certificate/incomecertificatevieew.html',context)

def view_incomestatus(request):
    ss = request.session["u_id"]
    obj = Incomecertificate.objects.filter(user_id=ss)
    context = {
        'x': obj
    }

    return render(request, 'certificate/incomecertificatestatus.html', context)


def post_castecertificate(request):
    ss = request.session["u_id"]
    if request.method == 'POST':
        obj = Castecertificate()
        obj.name = request.POST.get('name')
        obj.gender = request.POST.get('gen')
        obj.age = request.POST.get('age')
        obj.fatherormother_name = request.POST.get('nameoffather_mother')
        obj.address = request.POST.get('address')
        obj.religeon = request.POST.get('religeon')
        obj.caste = request.POST.get('caste')
        obj.pincode = request.POST.get('pin')
        obj.village = request.POST.get('village')
        obj.localbody = request.POST.get('localbody')
        obj.taluk = request.POST.get('taluk')
        obj.district = request.POST.get('district')
        myfile = request.FILES['addressproof']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.addressproof = myfile.name
        myfile = request.FILES['ageproof']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.ageproof = myfile.name
        myfile = request.FILES['casteproof']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.casteproof = myfile.name
        myfile = request.FILES['income']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.income = myfile.name
        myfile = request.FILES['photo']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.photo = myfile.name
        obj.email = request.POST.get('email')

        obj.user_id = ss
        obj.save()
        message = "You  registered successfully"
        context = {
            'msg': message
        }
        return render(request, 'certificate/casteccertificate.html', context)

    return render(request, 'certificate/casteccertificate.html')


def view_castecertificate(request):
    ss = request.session["u_id"]
    pp = Authority.objects.get(authority_id=ss)
    obj = Castecertificate.objects.filter(district__contains=pp.district)
    context = {
        'x': obj
    }

    return render(request, 'certificate/castecertificateview.html',context)

def view_castestatus(request):
    ss = request.session["u_id"]
    obj = Castecertificate.objects.filter(user_id=ss)
    context = {
        'x': obj
    }

    return render(request, 'certificate/castecertificatestatus.html', context)


def post_communitycertificate(request):



    return render(request, 'certificate/communitycertificate.html')


def apprvbirth(request,idd):
    obj=Birthregistration.objects.get(birth_id=idd)
    obj.status='Approved'
    obj.save()
    import smtplib
    try:
        ob = Birthregistration.objects.get(birth_id=obj.birth_id)
        email = "projectmailbg@gmail.com"
        sub = "Ksmart Regitration"
        msg = "Hi," + ob.name + " ,your birthregistration has been approved"
        text = f'subject : {sub} \n\n{msg}'
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(email, 'iqjjrhsyerovorav')
        print(ob.email)
        server.sendmail(email, str(ob.email), text)
    except:
        pass
    return view_birthnrewregistration(request)

def rejectbirth(request,idd):
    obj=Birthregistration.objects.get(birth_id=idd)
    obj.status='Rejected'
    obj.save()
    import smtplib
    try:
        ob = Birthregistration.objects.get(birth_id=obj.birth_id)
        email = "projectmailbg@gmail.com"
        sub = "Ksmart Regitration"
        msg = "Hi," + ob.name + " ,your birthregistration has been rejected"
        text = f'subject : {sub} \n\n{msg}'
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(email, 'iqjjrhsyerovorav')
        server.sendmail(email, str(ob.email), text)
    except:
        pass
    return view_birthnrewregistration(request)

import smtplib
def apprvdeath(request,idd):
    obj=Deathregistration.objects.get(death_id=idd)
    obj.status='Approved'
    obj.save()
    try:
        ob = Deathregistration.objects.get(death_id=obj.death_id)
        email = "projectmailbg@gmail.com"
        sub = "Ksmart Regitration"
        msg = "Hi," + ob.name + " ,your deathcertificate has been approved,proceed with your payment to download your certificate"
        text = f'subject : {sub} \n\n{msg}'
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(email, 'iqjjrhsyerovorav')
        server.sendmail(email, str(ob.email), text)
    except:
        pass
    return view_deathnewreg(request)

def rejectdeath(request,idd):
    obj=Deathregistration.objects.get(death_id=idd)
    obj.status='Rejected'
    obj.save()
    import smtplib
    try:
        ob = Birthregistration.objects.get(death_id=obj.death_id)
        email = "projectmailbg@gmail.com"
        sub = "Ksmart Regitration"
        msg = "Hi," + ob.name + " ,your deathcertificate has been rejected"
        text = f'subject : {sub} \n\n{msg}'
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(email, 'iqjjrhsyerovorav')
        server.sendmail(email, str(ob.email), text)
    except:
        pass
    return view_deathnewreg(request)

def apprvmrg(request,idd):
    obj=Marriagenewregistration.objects.get(marriage_id=idd)
    obj.status='Approved'
    obj.save()
    import smtplib
    try:
        ob = Birthregistration.objects.get(marriage_id=obj.marriage_id)
        email = "projectmailbg@gmail.com"
        sub = "Ksmart Regitration"
        msg = "Hi," + ob.name + " ,your marrriagecertificate has been approved,proceed with your payment to download your certificate"
        text = f'subject : {sub} \n\n{msg}'
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(email, 'iqjjrhsyerovorav')
        server.sendmail(email, str(ob.email), text)
    except:
        pass
    return view_marriagenewreg(request)

def rejectmrg(request,idd):
    obj=Marriagenewregistration.objects.get(marriage_id=idd)
    obj.status='Rejected'
    obj.save()
    import smtplib
    try:
        ob = Birthregistration.objects.get(marriage_id=obj.marriage_id)
        email = "projectmailbg@gmail.com"
        sub = "Ksmart Regitration"
        msg = "Hi," + ob.name + " ,your marriagecertificate has been rejected"
        text = f'subject : {sub} \n\n{msg}'
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(email, 'iqjjrhsyerovorav')
        server.sendmail(email, str(ob.email), text)
    except:
        pass
    return view_marriagenewreg(request)

def apprvincome(request,idd):
    obj=Incomecertificate.objects.get(income_id=idd)
    obj.status='Approved'
    obj.save()
    import smtplib
    try:
        ob = Birthregistration.objects.get(income_id=obj.income_id)
        email = "projectmailbg@gmail.com"
        sub = "Ksmart Regitration"
        msg = "Hi," + ob.name + " ,your incomecertificate has been approved,proceed with your payment to download your certificate"
        text = f'subject : {sub} \n\n{msg}'
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(email, 'iqjjrhsyerovorav')
        server.sendmail(email, str(ob.email), text)
    except:
        pass
    return view_incomecertificate(request)

def rejectincome(request,idd):
    obj=Incomecertificate.objects.get(income_id=idd)
    obj.status='Rejected'
    obj.save()
    import smtplib
    try:
        ob = Birthregistration.objects.get(income_id=obj.income_id)
        email = "projectmailbg@gmail.com"
        sub = "Ksmart Regitration"
        msg = "Hi," + ob.name + " ,your incomecertificate has been rejected"
        text = f'subject : {sub} \n\n{msg}'
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(email, 'iqjjrhsyerovorav')
        server.sendmail(email, str(ob.email), text)
    except:
        pass
    return view_incomecertificate(request)


def apprvcaste(request,idd):
    obj=Castecertificate.objects.get(caste_id=idd)
    obj.status='Approved'
    obj.save()
    import smtplib
    try:
        ob = Castecertificate.objects.get(caste_id=obj.caste_id)
        email = "projectmailbg@gmail.com"
        sub = "Ksmart Regitration"
        msg = "Hi," + ob.name + " ,your Castecertificate has been approved,proceed with your payment to download your certificate"
        text = f'subject : {sub} \n\n{msg}'
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(email, 'iqjjrhsyerovorav')
        server.sendmail(email, str(ob.email), text)
    except:
        pass
    return view_castecertificate(request)

def rejectcaste(request,idd):
    obj=Castecertificate.objects.get(caste_id=idd)
    obj.status='Rejected'
    obj.save()
    import smtplib
    try:
        ob = Castecertificate.objects.get(caste_id=obj.caste_id)
        email = "projectmailbg@gmail.com"
        sub = "Ksmart Regitration"
        msg = "Hi," + ob.name + " ,your castecertificate has been rejected"
        text = f'subject : {sub} \n\n{msg}'
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(email, 'iqjjrhsyerovorav')
        server.sendmail(email, str(ob.email), text)
    except:
        pass
    return view_castecertificate(request)



def upload_birthcertificate(request,idd):
    if request.method == 'POST':
        obj = Birthregistration.objects.get(birth_id=idd)
        myfile = request.FILES['certificate']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.uploadcertificate = myfile.name
        obj.save()
        import smtplib
        try:
            ob = Birthregistration.objects.get(birth_id=obj.birth_id)
            email = "projectmailbg@gmail.com"
            sub = "Ksmart Regitration"
            msg = "Hi," + ob.name + " your birth certificate is now avilabale,download now"
            text = f'subject : {sub} \n\n{msg}'
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(email, 'iqjjrhsyerovorav')
            server.sendmail(email, str(ob.email), text)
        except:
            pass


    return render(request, 'certificate/birthcertificateupload.html')



def upload_marriagecertificate(request,idd):
    if request.method == 'POST':
        obj = Marriagenewregistration.objects.get(marriage_id=idd)
        myfile = request.FILES['certificate']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.uploadcertificate = myfile.name
        obj.save()
        import smtplib
        try:
            ob = Marriagenewregistration.objects.get(marriage_id=obj.marriage_id)
            email = "projectmailbg@gmail.com"
            sub = "Ksmart Regitration"
            msg = "Hi," + ob.name + " your marriage certificate is now avilabale,download now"
            text = f'subject : {sub} \n\n{msg}'
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(email, 'iqjjrhsyerovorav')
            server.sendmail(email, str(ob.email), text)
        except:
            pass


    return render(request, 'certificate/marriagecertificateupload.html')

def upload_deathcertificate(request,idd):
    if request.method == 'POST':
        obj = Deathregistration.objects.get(death_id=idd)
        myfile = request.FILES['certificate']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.uploadcertificate = myfile.name
        obj.save()
        import smtplib
        try:
            ob = Deathregistration.objects.get(death_id=obj.death_id)
            email = "projectmailbg@gmail.com"
            sub = "Ksmart Regitration"
            msg = "Hi," + ob.name + " your death certificate is now avilabale,download now"
            text = f'subject : {sub} \n\n{msg}'
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(email, 'iqjjrhsyerovorav')
            server.sendmail(email, str(ob.email), text)
        except:
            pass


    return render(request, 'certificate/deathcertificateupload.html')


def upload_incomecertificate(request,idd):
    if request.method == 'POST':
        obj = Incomecertificate.objects.get(income_id=idd)
        myfile = request.FILES['certificate']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.uploadcertificate = myfile.name
        obj.save()
        import smtplib
        try:
            ob = Incomecertificate.objects.get(income_id=obj.income_id)
            email = "projectmailbg@gmail.com"
            sub = "Ksmart Regitration"
            msg = "Hi," + ob.name + " your income certificate is now avilabale,download now"
            text = f'subject : {sub} \n\n{msg}'
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(email, 'iqjjrhsyerovorav')
            server.sendmail(email, str(ob.email), text)
        except:
            pass


    return render(request, 'certificate/incomecertificateupload.html')


def upload_castecertificate(request,idd):
    if request.method == 'POST':
        obj =Castecertificate.objects.get(caste_id=idd)
        myfile = request.FILES['certificate']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.uploadcertificate = myfile.name
        obj.save()
        import smtplib
        try:
            ob = Castecertificate.objects.get(caste_id=obj.caste_id)
            email = "projectmailbg@gmail.com"
            sub = "Ksmart Regitration"
            msg = "Hi," + ob.name + " your caste certificate is now avilabale,download now"
            text = f'subject : {sub} \n\n{msg}'
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(email, 'iqjjrhsyerovorav')
            server.sendmail(email, str(ob.email), text)
        except:
            pass


    return render(request, 'certificate/castsecertificateupload.html')





from django.shortcuts import render
from .models import Bchain
from django.db.models import Max
from django.http import HttpResponse
# Create your views here.
import hashlib
import pyaes
import base64
from datetime import datetime


def genblock(request,img):
    uid=request.session["u_id"]
    # fsl = Bchain.objects.all()
    # try:

    dat=img


    hash=hashlib.md5(dat.encode())
    hash=hash.hexdigest()

    # previous valu get
    fsl = Bchain.objects.filter(user_id=uid).aggregate(Max('ind'))
    pvhash=0
    fid = list(fsl.values())[0]
    if not (fid is None):
        print(str(fid))
        obj = Bchain.objects.get(ind=fid)
        pvhash = obj.hashv
        # print("pvh")
        # print(str(pvhash))

    else:
        pvhash = 0
        fid = 0

    key = "12345"
    key = key.rjust(32, 'a')
    key = key.encode('utf-8')

    aes1 = pyaes.AESModeOfOperationCTR(key)
    ciphertext = aes1.encrypt(dat)
    basestr = base64.b64encode(ciphertext)
    print(basestr)
    ts=datetime.today()
    print(str(ts))


    sobj=Bchain()
    sobj.hashv=hash
    sobj.phashv=pvhash
    sobj.chdata=basestr
    sobj.tstamp=ts
    sobj.user_id=uid
    sobj.save()

    # except:
    #     fsl=0
    return HttpResponse(str(fsl))
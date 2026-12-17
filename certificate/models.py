from django.db import models
from user.models import User
# Create your models here.
class Certificate(models.Model):
    certificate_id = models.AutoField(primary_key=True)
    category = models.CharField(max_length=45)

    class Meta:
        managed = True
        db_table = 'certificate'

class Birthregistration(models.Model):
    birth_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=45)
    mothername = models.CharField(max_length=45)
    fathername = models.CharField(max_length=45)
    dob = models.DateField()
    gender = models.CharField(max_length=45)
    placeofbirth = models.CharField(max_length=45)
    address = models.CharField(max_length=45)
    district = models.CharField(max_length=45)
    localbodytype = models.CharField(max_length=45)
    localbody = models.CharField(max_length=45)
    parentsidproof = models.CharField(max_length=450)
    status = models.CharField(max_length=45)
    # user_id = models.IntegerField()
    user=models.ForeignKey(User, on_delete=models.CASCADE)
    # payment = models.CharField(max_length=45)
    email = models.CharField(max_length=45)
    pay_status = models.CharField(max_length=45)
    uploadcertificate = models.CharField(max_length=450)
    type = models.CharField(max_length=45)
    hospitalcertificate = models.CharField(max_length=450)

    class Meta:
        managed = True
        db_table = 'birthregistration'

class Marriagenewregistration(models.Model):
    marriage_id = models.AutoField(primary_key=True)
    husname = models.CharField(max_length=45)
    wifename = models.CharField(max_length=45)
    husnationality = models.CharField(max_length=45)
    wifenationality = models.CharField(max_length=45)
    husdob = models.DateField()
    wifedob = models.DateField()
    husoccupation = models.CharField(max_length=45)
    wifeoccupation = models.CharField(max_length=45)
    husaddress = models.CharField(max_length=45)
    wifeadress = models.CharField(max_length=45)
    husfather = models.CharField(max_length=45)
    wifefather = models.CharField(max_length=45)
    husmother = models.CharField(max_length=45)
    wifemother = models.CharField(max_length=45)
    huspic = models.CharField(max_length=450)
    wifepic = models.CharField(max_length=450)
    husidproof = models.CharField(max_length=450)
    wifeidproof = models.CharField(max_length=450)
    marriagepic = models.CharField(max_length=450)
    district = models.CharField(max_length=45)
    localbodytype = models.CharField(max_length=45)
    localbody = models.CharField(max_length=45)
    marriagedate = models.DateField()
    status = models.CharField(max_length=45)
    user_id = models.IntegerField()
    email = models.CharField(max_length=45)
    pay_status = models.CharField(max_length=45)
    uploadcertificate = models.CharField(max_length=450)
    type = models.CharField(max_length=45)

    class Meta:
        managed = True
        db_table = 'marriagenewregistration'



class Deathregistration(models.Model):
    death_id = models.AutoField(primary_key=True)
    deceasedname = models.CharField(max_length=45)
    dateofdeath = models.DateField()
    gender = models.CharField(max_length=45)
    address = models.CharField(max_length=45)
    father_huband_name = models.CharField(max_length=45)
    mother_wife_name = models.CharField(max_length=45)
    age = models.IntegerField()
    district = models.CharField(max_length=45)
    localbodytype = models.CharField(max_length=45)
    localbody = models.CharField(max_length=45)
    placeofdeath = models.CharField(max_length=45)
    medicalcertificate = models.CharField(max_length=450)
    status = models.CharField(max_length=45)
    user_id = models.IntegerField()
    email = models.CharField(max_length=45)
    pay_status = models.CharField(max_length=45)
    uploadcertificate = models.CharField(max_length=450)
    type = models.CharField(max_length=45)

    class Meta:
        managed = True
        db_table = 'deathregistration'


class Incomecertificate(models.Model):
    income_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=45)
    gender = models.CharField(max_length=45)
    age = models.IntegerField()
    fatherormother_name = models.CharField(max_length=45)
    address = models.CharField(max_length=45)
    pincode = models.IntegerField()
    localbody = models.CharField(max_length=45)
    village = models.CharField(max_length=45)
    taluk = models.CharField(max_length=45)
    district = models.CharField(max_length=45)
    adharno = models.IntegerField()
    id_proof = models.CharField(max_length=450)
    photo = models.CharField(max_length=450)
    income_proof = models.CharField(max_length=450)
    rationcard = models.CharField(max_length=450)
    landtax = models.CharField(max_length=450)
    salarycertificate = models.CharField(max_length=450)
    status = models.CharField(max_length=45)
    user_id = models.IntegerField()
    email = models.CharField(max_length=45)
    pay_status = models.CharField(max_length=45)
    uploadcertificate = models.CharField(max_length=450)

    class Meta:
        managed = True
        db_table = 'incomecertificate'



class Castecertificate(models.Model):
    caste_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=45)
    gender = models.CharField(max_length=45)
    age = models.IntegerField()
    fatherormother_name = models.CharField(max_length=45)
    address = models.CharField(max_length=45)
    religeon = models.CharField(max_length=45)
    caste = models.CharField(max_length=45)
    pincode = models.IntegerField()
    village = models.CharField(max_length=45)
    localbody = models.CharField(max_length=45)
    taluk = models.CharField(max_length=45)
    district = models.CharField(max_length=45)
    ageproof = models.CharField(max_length=450)
    casteproof = models.CharField(max_length=450)
    photo = models.CharField(max_length=450)
    incomecertificate = models.CharField(max_length=450)
    addressproof = models.CharField(max_length=450)
    email = models.CharField(max_length=45)
    status = models.CharField(max_length=45)
    user_id = models.IntegerField()
    pay_status = models.CharField(max_length=45)
    uploadcertificate = models.CharField(max_length=450)


    class Meta:
        managed = True
        db_table = 'castecertificate'


class FileHash(models.Model):
    hid = models.AutoField(primary_key=True)
    hash = models.CharField(max_length=100)

    class Meta:
        managed = True
        db_table = 'file_hash'

class Bchain(models.Model):
    ind = models.AutoField(primary_key=True)
    chdata = models.CharField(max_length=200)
    hashv = models.CharField(max_length=200)
    phashv = models.CharField(max_length=200)
    tstamp = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'bchain'


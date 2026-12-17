from django.db import models
from user.models import User
from certificate.models import Birthregistration
from certificate.models import Marriagenewregistration
from certificate.models import Deathregistration
from certificate.models import Incomecertificate
from certificate.models import Castecertificate

# Create your models here.
class Payment(models.Model):
    payment_id = models.AutoField(primary_key=True)
    bank_name = models.CharField(max_length=45)
    ifsc_code = models.CharField(max_length=45)
    account_no = models.IntegerField()
    amount = models.IntegerField()
    #user_id = models.IntegerField()
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    # birth_id = models.IntegerField()
    birth = models.ForeignKey(Birthregistration, on_delete=models.CASCADE)

    # marriage_id = models.IntegerField()
    marriage = models.ForeignKey(Marriagenewregistration, on_delete=models.CASCADE)
    # death_id = models.IntegerField()
    death = models.ForeignKey(Deathregistration, on_delete=models.CASCADE)
    # income_id = models.IntegerField()
    income = models.ForeignKey(Incomecertificate, on_delete=models.CASCADE)
    # caste_id = models.IntegerField()
    caste = models.ForeignKey(Castecertificate, on_delete=models.CASCADE)
    type = models.CharField(max_length=45)
    pay_status = models.CharField(max_length=45)


    class Meta:
        managed = True
        db_table = 'payment'


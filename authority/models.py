from django.db import models

# Create your models here.


class Authority(models.Model):
    authority_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=45)
    place = models.CharField(max_length=45)
    phone = models.CharField(max_length=20)
    username = models.CharField(max_length=45)
    password = models.CharField(max_length=45)
    status = models.CharField(max_length=45)
    email=models.CharField(max_length=45)
    district = models.CharField(max_length=45)


    class Meta:
        managed = True
        db_table = 'authority'


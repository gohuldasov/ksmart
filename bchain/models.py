# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey has `on_delete` set to the desired behavior.
#   * Remove `managed = True` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


from user.models import User


class Bchain(models.Model):
    ind = models.AutoField(primary_key=True)
    chdata = models.CharField(max_length=200)
    hashv = models.CharField(max_length=200)
    phashv = models.CharField(max_length=200)
    tstamp = models.DateTimeField()
    # user_id = models.IntegerField()
    user=models.ForeignKey(User, on_delete=models.CASCADE)

    class Meta:
        managed = True
        db_table = 'bchain'

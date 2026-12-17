from django.db import models

# Create your models here.


class User(models.Model):
    user_id = models.AutoField(primary_key=True)
    username = models.CharField(max_length=45)
    password = models.CharField(max_length=45)
    photo = models.CharField(max_length=500)
    age = models.IntegerField()
    dob = models.DateField()
    gender = models.CharField(max_length=45)
    address = models.CharField(max_length=45)
    pin = models.IntegerField()
    phone_no_field = models.CharField(db_column='phone no.', max_length=20)  # Field renamed to remove unsuitable characters. Field renamed because it ended with '_'.
    name = models.CharField(max_length=45)
    email = models.CharField(max_length=45)

    class Meta:
        managed = True
        db_table = 'user'



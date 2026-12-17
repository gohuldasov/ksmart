from django.db import models
from certificate.models import Certificate
from user.models import User

# Create your models here.

class Application(models.Model):
    application_id = models.AutoField(primary_key=True)
    # certificate_id = models.IntegerField()
    certificate=models.ForeignKey(Certificate, on_delete=models.CASCADE)
    #user_id = models.IntegerField()
    user=models.ForeignKey(User, on_delete=models.CASCADE)
    status = models.CharField(max_length=45)
    date = models.DateField()


    class Meta:
        managed = True
        db_table = 'application'

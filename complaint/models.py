from django.db import models
from user.models import User

class Complaint(models.Model):
    complaint_id = models.AutoField(primary_key=True)
    complaint = models.CharField(max_length=45)
    date = models.DateField()
    replay = models.CharField(max_length=45)
    #user_id = models.IntegerField()
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    replaydate = models.DateField()

    class Meta:
        managed = True
        db_table = 'complaint'

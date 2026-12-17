from django.db import models
from user.models import User


# Create your models here.
class Feedback(models.Model):
    feedback_id = models.AutoField(primary_key=True)
    feedback = models.CharField(max_length=45)
    date = models.DateField()
    user_id = models.IntegerField()
    satisfy = models.CharField(max_length=45)
    email = models.CharField(max_length=45)
    first_name = models.CharField(max_length=45)
    last_name = models.CharField(max_length=45)

    class Meta:
        managed = True
        db_table = 'feedback'
from django.db import models

# Create your models here.
class Notification(models.Model):
    notification_id = models.AutoField(primary_key=True)
    date = models.DateField()
    notification = models.CharField(max_length=450)

    class Meta:
        managed = True
        db_table = 'notification'

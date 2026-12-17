from django.db import models

# Create your models here.

from django.db import models

class Student(models.Model):
    sid = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    course_id = models.CharField(max_length=45)

    class Meta:
        managed = True
        db_table = 'student'

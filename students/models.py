from django.db import models

# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=50)
    age=models.IntegerField()


class Attendance(models.Model):
    student=models.ForeignKey(Student,on_delete=models.CASCADE)
    date=models.DateField(auto_now=True)
    status=models.BooleanField()


class Marks(models.Model):
        student=models.ForeignKey(Student,on_delete=models.CASCADE)
        subject=models.CharField(max_length=50)
        marks=models.IntegerField()

        
from django.db import models

class Student(models.Model):
    CLASS_CHOICES = [(str(i), f"Class {i}") for i in range(1, 11)]

    name = models.CharField(max_length=100)
    roll_no = models.IntegerField(unique=True)
    student_class = models.CharField(max_length=2, choices=CLASS_CHOICES, default='1')
    grade = models.CharField(max_length=10)
    profile_pic = models.ImageField(upload_to='student_pics/', default='default.png', blank=True, null=True)

    def __str__(self):
        return self.name
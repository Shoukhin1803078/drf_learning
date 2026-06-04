from django.db import models

# Create your models here.

class Teaching(models.Model):
    name = models.CharField(max_length=255)
    course_name = models.CharField(max_length=255)
    course_description = models.TextField()
    course_duration = models.IntegerField()
    course_price = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Teaching model is created. name: {self.name} - course_name: {self.course_name} is created."

class Student(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
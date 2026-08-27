from django.db import models

# Create your models here.

class Post(models.Model):
    name = models.CharField(max_length=50)
    body = models.TextField()
    is_published = models.BooleanField(default=False)
    date = models.DateField(auto_now_add=True)
    last_edited = models.DateField(auto_now=True)

#To let the name of the posts on DJANGO be the name of the body you gave the file
    def __str__(self):
        return self.name

class Students_Form(models.Model):
    name = models.CharField(max_length=59)
    email = models.EmailField()
    department = models.CharField()
    matric_number = models.CharField()
    
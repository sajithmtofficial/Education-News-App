from django.db import models

# Create your models here.
class login(models.Model):
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
    usertype = models.CharField(max_length=100)

class institution(models.Model):
    name =  models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    post = models.CharField(max_length=100)
    pin = models.CharField(max_length=10)
    image = models.CharField(max_length=100)
    licence = models.CharField(max_length=100)
    latitude = models.CharField(max_length=100)
    longitude = models.CharField(max_length=100)
    phone = models.CharField(max_length=10)
    email = models.CharField(max_length=100)
    LOGIN = models.ForeignKey(login, on_delete=models.CASCADE)

class user(models.Model):
    name = models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    post = models.CharField(max_length=100)
    pin = models.CharField(max_length=100)
    image = models.CharField(max_length=100)
    phone = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    LOGIN = models.ForeignKey(login, on_delete=models.CASCADE)

class feedback(models.Model):
    date = models.CharField(max_length=100)
    feedback = models.CharField(max_length=500)
    USER = models.ForeignKey(user, on_delete=models.CASCADE)

class notification(models.Model):
    date = models.CharField(max_length=100)
    notification = models.CharField(max_length=500)
    title = models.CharField(max_length=100)
    file = models.CharField(max_length=100)
    type = models.CharField(max_length=100)
    LOGIN = models.ForeignKey(login, on_delete=models.CASCADE)

class follow(models.Model):
    USER = models.ForeignKey(user, on_delete=models.CASCADE)
    INSTITUTION = models.ForeignKey(institution, on_delete=models.CASCADE)

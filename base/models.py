from django.db import models


class Images(models.Model):
    f = models.FileField(upload_to='img')
    s = models.FileField(upload_to='img')
    t = models.FileField(upload_to='img')
    l = models.FileField(upload_to='img')


class Data(models.Model):
    username = models.TextField()
    password = models.TextField()



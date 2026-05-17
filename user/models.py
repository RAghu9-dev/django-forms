from django.db import models

# Create your models here.

class Contact(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=100,choices=(
        ("Male","Male"),("Female","Female")),default="Male")
    phone_num=models.CharField(max_length=10,null=True,blank=True)
    comment=models.CharField(max_length=1000000)

    def __str__(self):
        return self.name
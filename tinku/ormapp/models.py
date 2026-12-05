from django.db import models
class Order(models.Model):
    ID_NO = models.BigAutoField(primary_key=True)
    NAME = models.CharField(max_length=20)
    NUMBER_OF_ORDERS = models.IntegerField(blank=True)
    DATE_OF_DELIVERY = models.DateField(blank=True)
    PHONE_NO = models.IntegerField(null=True,default=0)
    ADDRESS = models.CharField(max_length=30,default="NA")
    NAME_OF_THE_AGENT = models.CharField(max_length=30,default="NA")


# Create your models here.

# Create your models here.

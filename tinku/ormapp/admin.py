from django.contrib import admin
from .models import Order

class OrderAdmin(admin.ModelAdmin):
    list_display = ("ID_NO","NAME","NUMBER_OF_ORDERS","DATE_OF_DELIVERY","PHONE_NO","ADDRESS","NAME_OF_THE_AGENT")

admin.site.register(Order,OrderAdmin)


# register your models here.

from django.contrib import admin
from .models import Client, RepairOrder, Car, Service, OrderService

# Register your models here.
admin.site.register(Client)
admin.site.register(RepairOrder)
admin.site.register(Car)
admin.site.register(Service)
admin.site.register(OrderService)
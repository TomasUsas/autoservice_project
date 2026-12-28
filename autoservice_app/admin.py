from django.contrib import admin
from django.forms import fields

from .models import Client, RepairOrder, Car, Service, OrderService

class CarAdmin(admin.ModelAdmin):
    list_display = [ "client", "marke", "modelis", "metai", "vin", "valstybiniai"]
    list_filter = ["client", "marke", "modelis", "vin", "valstybiniai"]


class OrderServiceInline(admin.TabularInline):
    model = OrderService
    extra = 0

class RepairOrderAdmin(admin.ModelAdmin):
    list_display = ["car", "data", "statusas"]
    inlines = [OrderServiceInline]

class ServiceAdmin(admin.ModelAdmin):
    list_display = ["pavadinimas", "kaina", "darbo_valandos"]


# Register your models here.
admin.site.register(Client)
admin.site.register(RepairOrder, RepairOrderAdmin)
admin.site.register(Car, CarAdmin,)
admin.site.register(Service, ServiceAdmin,)
admin.site.register(OrderService)
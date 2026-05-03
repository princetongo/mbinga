from django.contrib import admin
from .models import VIPProfile, Service, Booking


@admin.register(VIPProfile)
class VIPProfileAdmin(admin.ModelAdmin):
    list_display = ('business_name', 'user', 'location', 'is_verified')


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'vip', 'price', 'duration_minutes')


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('customer', 'vip', 'service', 'date', 'time', 'status')
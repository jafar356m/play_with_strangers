from django.contrib import admin
from .models import Turf, TurfSlot


@admin.register(Turf)
class TurfAdmin(admin.ModelAdmin):
    list_display = ['name', 'city', 'size', 'price_per_hour', 'is_active', 'created_at']
    search_fields = ['name', 'city', 'address']
    list_filter = ['is_active', 'city', 'size', 'turf_type']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(TurfSlot)
class TurfSlotAdmin(admin.ModelAdmin):
    list_display = ['turf', 'date', 'start_time', 'end_time', 'is_booked', 'match']
    search_fields = ['turf__name']
    list_filter = ['is_booked', 'date']
    readonly_fields = ['created_at']

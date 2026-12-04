from django.contrib import admin
from AppointmentApp.models import Appointment


@admin.action(description='Update selected appointments to confirmed')
def confirm_appointments(modeladmin, request, queryset):
    queryset.update(status='confirmed')


@admin.register(Appointment)
class AppointmentAdminPersonaliser(admin.ModelAdmin):
    list_display = ('reason', 'status', 'appointment_date')
    list_filter = ('status', 'reason')
    list_per_page = 10
    list_editable = ('status',)
    search_fields = ('reason', 'status')
    readonly_fields = ('created_at', 'updated_at')
    actions = [confirm_appointments]
    fieldsets = (
        ('doctor/patient', {
            'fields': ('doctor', 'patient'),
        }),
        ('rdv description', {
            'fields': ('reason', 'status'),
        }),
        ('rdv date and time', {
            'fields': ('appointment_date', 'created_at', 'updated_at'),
        }),
    )
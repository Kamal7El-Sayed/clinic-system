from django.contrib import admin

# Register your models here.

from .models import Doctor, Patient , Appointment, Visit, Invoice


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ("user", "specialty", "license_number", "consultation_fee")
    search_fields = ("user__username", "specialty", "license_number")


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "phone", "national_id", "created_at")
    search_fields = ("first_name", "last_name", "phone", "national_id")
    list_filter = ("gender",)


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("patient", "doctor", "start_time", "end_time", "status")
    list_filter = ("status", "doctor")
    search_fields = ("patient__first_name", "patient__last_name", "doctor__user__username")
    date_hierarchy = "start_time"


@admin.register(Visit)
class VisitAdmin(admin.ModelAdmin):
    list_display = ("appointment", "created_at")
    search_fields = (
        "appointment__patient__first_name",
        "appointment__patient__last_name",
    )


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ("id", "visit", "amount", "payment_status", "issued_at", "paid_at")
    list_filter = ("payment_status",)
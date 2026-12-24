from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets

from .models import Doctor, Patient, Appointment, Visit, Invoice
from .serializers import DoctorSerializer, PatientSerializer, AppointmentSerializer, VisitSerializer, InvoiceSerializer



class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer




class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.select_related("user").order_by("id")
    serializer_class = DoctorSerializer




class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = Appointment.objects.select_related("patient", "doctor__user")
    serializer_class = AppointmentSerializer


class VisitViewSet(viewsets.ModelViewSet):
    queryset = Visit.objects.select_related(
        "appointment__patient", "appointment__doctor__user"
    )
    serializer_class = VisitSerializer

class InvoiceViewSet(viewsets.ModelViewSet):
    queryset = Invoice.objects.select_related("visit__appointment__patient")
    serializer_class = InvoiceSerializer
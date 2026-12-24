from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from accounts.permissions import IsAdminOrDoctor
from accounts.permissions import IsAdminReceptionistOrDoctor
from accounts.permissions import IsAdminOrReadOnly
from accounts.permissions import IsAdminOrReceptionistForInvoices
from accounts.permissions import IsAdminOrReceptionistForPatients

from .models import Doctor, Patient, Appointment, Visit, Invoice
from .serializers import DoctorSerializer, PatientSerializer, AppointmentSerializer, VisitSerializer, InvoiceSerializer



class PatientViewSet(viewsets.ModelViewSet):
    serializer_class = PatientSerializer
    permission_classes = [IsAdminOrReceptionistForPatients]

    def get_queryset(self):
        user = self.request.user

        if user.role in ["ADMIN", "RECEPTIONIST"]:
            return Patient.objects.all()

        if user.role == "DOCTOR":
            return Patient.objects.filter(
                appointments__doctor__user=user
            ).distinct()

        return Patient.objects.none()


class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.select_related("user").order_by("id")
    serializer_class = DoctorSerializer
    permission_classes = [IsAdminOrReadOnly]



class AppointmentViewSet(viewsets.ModelViewSet):
    serializer_class = AppointmentSerializer
    permission_classes = [IsAdminReceptionistOrDoctor]

    def get_queryset(self):
        user = self.request.user

        if user.role in ["ADMIN", "RECEPTIONIST"]:
            return Appointment.objects.select_related(
                "patient", "doctor__user"
            )

        if user.role == "DOCTOR":
            return Appointment.objects.filter(
                doctor__user=user
            ).select_related("patient", "doctor__user")

        return Appointment.objects.none()


class VisitViewSet(viewsets.ModelViewSet):
    serializer_class = VisitSerializer
    permission_classes = [IsAdminOrDoctor]

    def get_queryset(self):
        user = self.request.user

        if user.role == "ADMIN":
            return Visit.objects.select_related(
                "appointment__patient",
                "appointment__doctor__user"
            )

        if user.role == "DOCTOR":
            return Visit.objects.filter(
                appointment__doctor__user=user
            ).select_related(
                "appointment__patient",
                "appointment__doctor__user"
            )

        return Visit.objects.none()


class InvoiceViewSet(viewsets.ModelViewSet):
    serializer_class = InvoiceSerializer
    permission_classes = [IsAdminOrReceptionistForInvoices]

    queryset = Invoice.objects.select_related(
        "visit__appointment__patient"
    )
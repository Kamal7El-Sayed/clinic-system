from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets

from .models import Doctor, Patient
from .serializers import DoctorSerializer, PatientSerializer


class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer




class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.select_related("user").order_by("id")
    serializer_class = DoctorSerializer
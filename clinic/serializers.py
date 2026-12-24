from rest_framework import serializers
from .models import Doctor, Patient, Appointment, Visit
from django.core.exceptions import ValidationError as DjangoValidationError



class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = "__all__"
        read_only_fields = ("id", "created_at")




class DoctorSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source="user.username", read_only=True)
    full_name = serializers.CharField(source="user.get_full_name", read_only=True)

    class Meta:
        model = Doctor
        fields = (
            "id", "user", "username", "full_name",
            "specialty", "license_number", "consultation_fee",
        )




class AppointmentSerializer(serializers.ModelSerializer):
    patient_name = serializers.StringRelatedField(source="patient")
    doctor_name = serializers.StringRelatedField(source="doctor")

    class Meta:
        model = Appointment
        fields = (
            "id", "patient", "patient_name", "doctor", "doctor_name",
            "start_time", "end_time", "status", "reason", "created_at",
        )

    def validate(self, attrs):
        # نسخة مؤقتة من الميعاد، مش بتتحفظ
        appointment = Appointment(pk=self.instance.pk if self.instance else None)

        for field in ("patient", "doctor", "start_time", "end_time", "status"):
            value = attrs.get(field, getattr(self.instance, field, None))
            if value is not None:
                setattr(appointment, field, value)

        try:
            appointment.clean()
        except DjangoValidationError as e:
            raise serializers.ValidationError({"non_field_errors": e.messages})

        return attrs




class VisitSerializer(serializers.ModelSerializer):
    patient_name = serializers.StringRelatedField(source="appointment.patient")
    doctor_name = serializers.StringRelatedField(source="appointment.doctor")

    class Meta:
        model = Visit
        fields = (
            "id", "appointment", "patient_name", "doctor_name",
            "diagnosis", "treatment", "prescription", "notes", "created_at",
        )

    def validate_appointment(self, appointment):
        if appointment.status == Appointment.Status.CANCELLED:
            raise serializers.ValidationError(
                "Cannot create a visit for a cancelled appointment."
            )
        return appointment
from rest_framework.routers import DefaultRouter

from .views import DoctorViewSet, PatientViewSet, AppointmentViewSet, VisitViewSet

router = DefaultRouter()
router.register("patients", PatientViewSet, basename="patient")
router.register("doctors", DoctorViewSet, basename="doctor")
router.register("appointments", AppointmentViewSet, basename="appointment")
router.register("visits", VisitViewSet, basename="visit")

urlpatterns = router.urls



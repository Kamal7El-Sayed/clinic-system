from rest_framework.routers import DefaultRouter

from .views import DoctorViewSet, PatientViewSet, AppointmentViewSet, VisitViewSet, InvoiceViewSet

router = DefaultRouter()
router.register("patients", PatientViewSet, basename="patient")
router.register("doctors", DoctorViewSet, basename="doctor")
router.register("appointments", AppointmentViewSet, basename="appointment")
router.register("visits", VisitViewSet, basename="visit")
router.register("invoices", InvoiceViewSet, basename="invoice")

urlpatterns = router.urls



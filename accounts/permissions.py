from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsAdmin(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role == "ADMIN"
        )


class IsAdminOrReceptionist(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role in ["ADMIN", "RECEPTIONIST"]
        )


class IsAdminOrReadOnly(BasePermission):

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return request.user.is_authenticated

        return (
            request.user.is_authenticated
            and request.user.role == "ADMIN"
        )


class IsAdminDoctorOrReadOnly(BasePermission):

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return request.user.is_authenticated

        return (
            request.user.is_authenticated
            and request.user.role in ["ADMIN", "DOCTOR"]
        )



class IsAdminReceptionistOrDoctor(BasePermission):

    def has_permission(self, request, view):
        user = request.user

        if not user.is_authenticated:
            return False

        if user.role == "ADMIN":
            return True

        if user.role == "RECEPTIONIST":
            return request.method in SAFE_METHODS or request.method in [
                "POST", "PUT", "PATCH"
            ]

        if user.role == "DOCTOR":
            return request.method in SAFE_METHODS or request.method in [
                "PUT", "PATCH"
            ]

        return False

    def has_object_permission(self, request, view, obj):
        user = request.user

        if user.role == "ADMIN":
            return True

        if user.role == "RECEPTIONIST":
            return request.method in SAFE_METHODS or request.method in [
                "PUT", "PATCH"
            ]

        if user.role == "DOCTOR":
            return (
                obj.doctor.user_id == user.id
                and request.method in SAFE_METHODS + ("PUT", "PATCH")
            )

        return False


class IsAdminOrDoctor(BasePermission):

    def has_permission(self, request, view):
        user = request.user

        if not user.is_authenticated:
            return False

        if user.role == "ADMIN":
            return True

        if user.role == "DOCTOR":
            return request.method in SAFE_METHODS or request.method in [
                "POST", "PUT", "PATCH"
            ]

        return False

    def has_object_permission(self, request, view, obj):
        user = request.user

        if user.role == "ADMIN":
            return True

        if user.role == "DOCTOR":
            return (
                obj.appointment.doctor.user_id == user.id
                and request.method in SAFE_METHODS + ("PUT", "PATCH")
            )

        return False



class IsAdminOrReceptionistForInvoices(BasePermission):

    def has_permission(self, request, view):
        user = request.user

        if not user.is_authenticated:
            return False

        return user.role in ["ADMIN", "RECEPTIONIST"]


class IsAdminOrReceptionistForPatients(BasePermission):

    def has_permission(self, request, view):
        user = request.user

        if not user.is_authenticated:
            return False

        return user.role in ["ADMIN", "RECEPTIONIST", "DOCTOR"]

    def has_object_permission(self, request, view, obj):
        user = request.user

        if user.role in ["ADMIN", "RECEPTIONIST"]:
            return request.method in SAFE_METHODS or request.method in [
                "POST", "PUT", "PATCH"
            ]

        if user.role == "DOCTOR":
            return (
                request.method in SAFE_METHODS
                and obj.appointments.filter(doctor__user=user).exists()
            )

        return False
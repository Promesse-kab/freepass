from rest_framework import viewsets, permissions, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Employee
from .serializers import EmployeeSerializer


class ReadOnlyIfUnauthenticated(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return bool(request.user and request.user.is_authenticated)


class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all().order_by('-updated_at')
    serializer_class = EmployeeSerializer
    permission_classes = [ReadOnlyIfUnauthenticated]

    filter_backends = [filters.SearchFilter]
    search_fields = ['matricule', 'first_name', 'last_name', 'nfc_uid']


    # ========================
    #  Recherche par UID NFC
    # ========================
    @action(detail=False, methods=['get'])
    def lookup_nfc(self, request):
        uid = request.query_params.get("nfc_uid")
        if not uid:
            return Response({"detail": "nfc_uid parameter required"}, status=400)

        try:
            employee = Employee.objects.get(nfc_uid=uid, active=True)
            return Response(EmployeeSerializer(employee).data)
        except Employee.DoesNotExist:
            return Response({"detail": "Employee not found or inactive"}, status=404)
        except Employee.MultipleObjectsReturned:
            return Response({"detail": "Multiple employees found"}, status=409)


    # ========================
    #  Écriture NFC — fournit le payload JSON pour le tag
    # ========================
    @action(detail=True, methods=['post'])
    def write_nfc(self, request, pk=None):
        employee = self.get_object()

        payload = {
            "id": employee.id,
            "matricule": employee.matricule,
            "first_name": employee.first_name,
            "last_name": employee.last_name
        }

        return Response({"content": payload})


    # ========================
    #  Enregistrer UID NFC
    # ========================
    @action(detail=True, methods=['post'])
    def enroll_nfc(self, request, pk=None):
        employee = self.get_object()
        uid = request.data.get("nfc_uid")

        if not uid:
            return Response({"detail": "nfc_uid required"}, status=400)

        employee.nfc_uid = uid
        employee.save()
        return Response(EmployeeSerializer(employee).data)


    # ========================
    # Empreinte digitale
    # ========================
    @action(detail=True, methods=['post'])
    def enroll_fingerprint(self, request, pk=None):
        employee = self.get_object()
        template = request.data.get("template")

        if not template:
            return Response({"detail": "template required"}, status=400)

        employee.fingerprint_template = template
        employee.save()
        return Response(EmployeeSerializer(employee).data)


    # ========================
    #  Désactivation
    # ========================
    @action(detail=True, methods=['post'])
    def deactivate(self, request, pk=None):
        employee = self.get_object()
        employee.active = False
        employee.save()
        return Response(EmployeeSerializer(employee).data)

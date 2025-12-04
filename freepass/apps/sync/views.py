from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from apps.employees.models import Employee
from apps.employees.serializers import EmployeeSerializer
from apps.events.models import EventLog
from apps.events.serializers import EventLogSerializer
from django.utils import timezone
from django.db import transaction

class SyncPullView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        last_sync = request.data.get('last_sync')
        # convert last_sync safely
        try:
            if last_sync:
                from django.utils.dateparse import parse_datetime
                last_dt = parse_datetime(last_sync)
            else:
                last_dt = None
        except Exception:
            last_dt = None

        employees = Employee.objects.filter(updated_at__gt=last_dt) if last_dt else Employee.objects.all()
        events = EventLog.objects.filter(created_at__gt=last_dt) if last_dt else EventLog.objects.all()

        data = {
            'employees': EmployeeSerializer(employees, many=True).data,
            'events': EventLogSerializer(events, many=True).data,
            'server_time': timezone.now()
        }
        return Response(data)

class SyncPushView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        employees = request.data.get('employees', [])
        events = request.data.get('events', [])
        created = 0
        upserted = 0

        # Use transaction for atomic-ish behavior per request
        with transaction.atomic():
            # events (idempotent by client_event_id)
            for ev in events:
                client_event_id = ev.get('client_event_id')
                if client_event_id and EventLog.objects.filter(client_event_id=client_event_id).exists():
                    continue
                serializer = EventLogSerializer(data=ev)
                if serializer.is_valid():
                    serializer.save()
                    created += 1

            # employees upsert by uuid or matricule
            for emp in employees:
                uuid_val = emp.get('uuid')
                matricule = emp.get('matricule')
                defaults = emp.copy()
                # avoid trying to set pk/id
                defaults.pop('id', None)
                if uuid_val:
                    obj, created_flag = Employee.objects.update_or_create(uuid=uuid_val, defaults=defaults)
                    upserted += 1
                elif matricule:
                    obj, created_flag = Employee.objects.update_or_create(matricule=matricule, defaults=defaults)
                    upserted += 1

        return Response({'events_created': created, 'employees_upserted': upserted}, status=status.HTTP_200_OK)

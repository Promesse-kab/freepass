from rest_framework import viewsets, permissions
from .models import EventLog
from .serializers import EventLogSerializer
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status

class EventViewSet(viewsets.ModelViewSet):
    queryset = EventLog.objects.all()
    serializer_class = EventLogSerializer
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=False, methods=['post'], url_path='batch')
    def batch_create(self, request):
        serializer = EventLogSerializer(data=request.data, many=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({'created': len(serializer.data)}, status=status.HTTP_201_CREATED)

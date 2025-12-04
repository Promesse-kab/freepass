# freepass/apps/employees/serializers.py
from rest_framework import serializers
from .models import Employee

class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = '__all__'
        read_only_fields = ('uuid', 'created_at', 'updated_at')

class NFCWriteSerializer(serializers.Serializer):
    content = serializers.CharField()

# Dans serializers.py
class NFCEmrollSerializer(serializers.Serializer):
    # Ce serializer sert uniquement à valider les données POST pour l'enroll_nfc
    nfc_uid = serializers.CharField(max_length=128)

class FingerprintEnrollSerializer(serializers.Serializer):
    # Ce serializer sert uniquement à valider les données POST pour l'enroll_fingerprint
    template = serializers.CharField() # Le type doit correspondre au TextField du modèle
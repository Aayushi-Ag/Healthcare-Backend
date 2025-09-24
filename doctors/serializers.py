from rest_framework import serializers
from .models import Doctor

class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')
    
    def validate_license_number(self, value):
        # Check if license number exists for other doctors (exclude current instance in update)
        instance = getattr(self, 'instance', None)
        if Doctor.objects.filter(license_number=value).exclude(pk=instance.pk if instance else None).exists():
            raise serializers.ValidationError("Doctor with this license number already exists")
        return value
    
    def validate_email(self, value):
        # Check if email exists for other doctors (exclude current instance in update)
        instance = getattr(self, 'instance', None)
        if Doctor.objects.filter(email=value).exclude(pk=instance.pk if instance else None).exists():
            raise serializers.ValidationError("Doctor with this email already exists")
        return value
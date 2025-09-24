from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import PatientDoctorMapping
from .serializers import PatientDoctorMappingSerializer

@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def mapping_list_create(request):
    """
    GET /api/mappings/ - Retrieve all patient-doctor mappings
    POST /api/mappings/ - Assign a doctor to a patient
    """
    if request.method == 'GET':
        mappings = PatientDoctorMapping.objects.filter(is_active=True)
        serializer = PatientDoctorMappingSerializer(mappings, many=True)
        return Response(serializer.data)
    
    elif request.method == 'POST':
        serializer = PatientDoctorMappingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_patient_doctors(request, patient_id):
    """
    GET /api/mappings/<patient_id>/ - Get all doctors assigned to a specific patient
    """
    mappings = PatientDoctorMapping.objects.filter(
        patient_id=patient_id, 
        is_active=True
    )
    serializer = PatientDoctorMappingSerializer(mappings, many=True)
    return Response(serializer.data)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_mapping(request, pk):
    """
    DELETE /api/mappings/<id>/ - Remove a doctor from a patient
    """
    mapping = get_object_or_404(PatientDoctorMapping, pk=pk)
    mapping.delete()
    return Response({'message': 'Patient-Doctor mapping deleted successfully'}, 
                   status=status.HTTP_204_NO_CONTENT)
from django.urls import path
from . import views

urlpatterns = [
    # path('', views.get_patients, name='get_patients'),
    # path('create/', views.create_patient, name='create_patient'),
    # path('<int:pk>/', views.patient_detail, name='patient_detail'),
    path('', views.patient_list_create, name='patient_list_create'),
    path('<int:pk>/', views.patient_detail, name='patient_detail'),
]
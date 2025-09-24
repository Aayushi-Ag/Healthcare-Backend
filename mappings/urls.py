# from django.urls import path
# from . import views

# urlpatterns = [
#     path('', views.get_mappings, name='get_mappings'),
#     path('create/', views.create_mapping, name='create_mapping'),
#     path('<int:patient_id>/', views.get_patient_doctors, name='get_patient_doctors'),
#     path('delete/<int:pk>/', views.delete_mapping, name='delete_mapping'),
# ]

from django.urls import path
from . import views

urlpatterns = [
    path('', views.mapping_list_create, name='mapping_list_create'),
    path('<int:patient_id>/', views.get_patient_doctors, name='get_patient_doctors'),
    path('delete/<int:pk>/', views.delete_mapping, name='delete_mapping'),
]
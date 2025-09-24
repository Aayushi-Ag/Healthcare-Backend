# from django.urls import path
# from . import views

# urlpatterns = [
#     path('', views.get_doctors, name='get_doctors'),
#     path('create/', views.create_doctor, name='create_doctor'),
#     path('<int:pk>/', views.doctor_detail, name='doctor_detail'),
# ]
from django.urls import path
from . import views

urlpatterns = [
    path('', views.doctor_list_create, name='doctor_list_create'),
    path('<int:pk>/', views.doctor_detail, name='doctor_detail'),
]
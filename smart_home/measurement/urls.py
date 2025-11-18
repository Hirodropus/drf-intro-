from django.urls import path
from . import views

urlpatterns = [
    path('sensors/', views.SensorList.as_view(), name='sensor-list'),
    path('sensors/<int:pk>/', views.SensorDetail.as_view(), name='sensor-detail'),
    path('measurements/', views.MeasurementCreate.as_view(), name='measurement-create'),
]
from django.urls import path
from . import views

urlpatterns = [
    path("appointments/available/", views.available_times),
    path("appointments/", views.create_appointment),
    path("appointments/all/", views.all_appointments),
]
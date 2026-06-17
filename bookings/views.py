from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Appointment
from .serializers import AppointmentSerializer
from datetime import datetime, timedelta

def generate_times(start="09:00", end="17:00", interval=30):
    times = []
    current = datetime.strptime(start, "%H:%M")
    end_time = datetime.strptime(end, "%H:%M")
    while current <= end_time:
        times.append(current.strftime("%H:%M"))
        current += timedelta(minutes=interval)
    return times

@api_view(["GET"])
def available_times(request):
    date = request.GET.get("date")
    if not date:
        return Response({"available_times": []})

    all_times = generate_times()
    booked = Appointment.objects.filter(date=date).values_list("time", flat=True)
    booked_times = [t.strftime("%H:%M") for t in booked]

    available = [t for t in all_times if t not in booked_times]
    return Response({"available_times": available})

@api_view(["POST"])
def create_appointment(request):
    serializer = AppointmentSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=400)

@api_view(["GET"])
def all_appointments(request):
    appointments = Appointment.objects.all()
    serializer = AppointmentSerializer(appointments, many=True)
    return Response(serializer.data)
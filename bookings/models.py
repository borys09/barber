from django.db import models

class Appointment(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    date = models.DateField()
    time = models.TimeField()

    class Meta:
        unique_together = ("date", "time")  # blokuje podwójne rezerwacje

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.date} {self.time}"
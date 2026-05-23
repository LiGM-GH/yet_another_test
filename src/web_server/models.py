from typing import override
from django.db import models


class Parking(models.Model):
    creation_date = models.DateField()
    # The longest city name on Earth as of today
    # is considered to be 163 letters long excluding spaces
    # which means it's safe to assume city name will be above 200 chars.
    city = models.CharField(max_length=200)
    address = models.CharField(max_length=300)
    guarded = models.BooleanField()
    responsible = models.CharField(max_length=200)
    available_mon_start = models.TimeField(null = True, blank=True)
    available_mon_end   = models.TimeField(null = True, blank=True)
    available_tue_start = models.TimeField(null = True, blank=True)
    available_tue_end   = models.TimeField(null = True, blank=True)
    available_wed_start = models.TimeField(null = True, blank=True)
    available_wed_end   = models.TimeField(null = True, blank=True)
    available_thu_start = models.TimeField(null = True, blank=True)
    available_thu_end   = models.TimeField(null = True, blank=True)
    available_fri_start = models.TimeField(null = True, blank=True)
    available_fri_end   = models.TimeField(null = True, blank=True)
    available_sat_start = models.TimeField(null = True, blank=True)
    available_sat_end   = models.TimeField(null = True, blank=True)
    available_sun_start = models.TimeField(null = True, blank=True)
    available_sun_end   = models.TimeField(null = True, blank=True)

    def available_days(self) -> dict[str, bool]:
        return {
            "mon": self.available_mon_start is not None,
            "tue": self.available_tue_start is not None,
            "wed": self.available_wed_start is not None,
            "thu": self.available_thu_start is not None,
            "fri": self.available_fri_start is not None,
            "sat": self.available_sat_start is not None,
            "sun": self.available_sun_start is not None,
        }

    @override
    def __str__(self):
        days = self.available_days()
        return f"Parking{{ created: {self.creation_date}, city: '{self.city}', address: '{self.address}', guarded: {self.guarded}, responsible: '{self.responsible}', available: {list(filter(lambda key: days[key], days.keys()))} }}"

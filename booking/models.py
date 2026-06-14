from django.db import models

# Create your models here.
from django.db import models

class BookingEnquiry(models.Model):
    # The dropdown choices need to be defined as a tuple of tuples
    SERVICE_CHOICES = [
        ('Hotel Booking', 'Hotel Booking'),
        ('Sightseeing Taxi', 'Sightseeing Taxi'),
        ('Tatkal Train Ticket', 'Tatkal Train Ticket'),
        ('Flight Booking', 'Flight Booking'),
        ('Bus Booking', 'Bus Booking'),
        ('Tour Package', 'Tour Package'),
    ]

    # Matching the HTML form fields:
    full_name = models.CharField(max_length=100)
    
    # We use CharField for phones, NOT IntegerField, to support '+' signs and spaces (e.g., +91 96411...)
    phone = models.CharField(max_length=20) 
    
    service_needed = models.CharField(max_length=50, choices=SERVICE_CHOICES, blank=True)
    travel_date = models.DateField(null=True, blank=True)
    
    origin = models.CharField(max_length=100, blank=True)
    destination = models.CharField(max_length=100, blank=True)
    
    # TextField is for long paragraphs (the Message box)
    message = models.TextField(blank=True)

    # Pro-tip: Always track WHEN a request was submitted!
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - {self.service_needed} ({self.created_at.strftime('%Y-%m-%d')})"

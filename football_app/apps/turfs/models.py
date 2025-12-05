"""
Turf and slot models for managing football turfs and their availability.
"""
from django.db import models
from django.core.validators import MinValueValidator


class Turf(models.Model):
    """Football turf/ground model."""
    name = models.CharField(max_length=255)
    description = models.TextField()
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    pincode = models.CharField(max_length=10)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    
    # Pricing
    price_per_hour = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    
    # Features
    amenities = models.JSONField(default=list, help_text="List of amenities like parking, changing room, etc.")
    turf_type = models.CharField(max_length=50, default='artificial')  # artificial, natural, hybrid
    size = models.CharField(max_length=50, help_text="e.g., 5v5, 7v7, 11v11")
    
    # Media
    cover_image = models.ImageField(upload_to='turfs/', blank=True, null=True)
    images = models.JSONField(default=list, help_text="List of image URLs")
    
    # Contact
    contact_name = models.CharField(max_length=255)
    contact_phone = models.CharField(max_length=15)
    contact_email = models.EmailField(blank=True)
    
    # Status
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} - {self.city}"

    class Meta:
        ordering = ['-created_at']


class TurfSlot(models.Model):
    """Time slots for turf bookings."""
    turf = models.ForeignKey(Turf, on_delete=models.CASCADE, related_name='slots')
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    is_booked = models.BooleanField(default=False)
    match = models.ForeignKey(
        'matches.Match',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='turf_slot'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.turf.name} - {self.date} {self.start_time}-{self.end_time}"

    class Meta:
        ordering = ['date', 'start_time']
        unique_together = ['turf', 'date', 'start_time', 'end_time']

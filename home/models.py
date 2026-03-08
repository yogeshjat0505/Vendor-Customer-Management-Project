from django.db import models

class Vendor(models.Model):
    name = models.CharField(max_length=100, unique=True)  # Optional: enforce uniqueness at DB level
    company = models.CharField(max_length=150, blank=True)

    def __str__(self):
        return self.name

class Customer(models.Model):
    name = models.CharField(max_length=100, unique=True)
    email = models.EmailField(blank=True, unique=True)
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE, related_name="customers")

    def __str__(self):
        return f"{self.name} ({self.vendor.name})"

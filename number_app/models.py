from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

class User(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    date_of_birth = models.DateField()

    def __str__(self):
        return self.name

class Phone(models.Model):
    phone_number = PhoneNumberField(blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="phones")

    def __str__(self):
        return f"{self.phone_number} ({self.user.name})"
from django.db import models

# Create your models here.
class Patient(models.Model):
    patient_id = models.CharField(max_length=20, unique=True )
    name=models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    contact_number = models.CharField(max_length=15)
    gender = models.CharField(max_length=10, choices=[('Male', 'Male'), ('Female', 'Female'), ('Other', 'Other')] ,blank=True, null=True)
    age = models.PositiveIntegerField(default=0)
    address = models.TextField()

    def __str__(self):
        return self.name

class Payment(models.Model):
    patient_name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=15)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateField(auto_now_add=True)
    transaction_id =models.CharField(max_length=100, blank=True, null=True)
    
    def __str__(self):
        return f"Payment {self.transaction_id}"

    
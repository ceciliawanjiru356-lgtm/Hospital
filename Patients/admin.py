from django.contrib import admin

from Patients.models import Patient, Payment

# Register your models here.
admin.site.register(Patient)
admin.site.register(Payment)
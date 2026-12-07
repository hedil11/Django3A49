from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, RegexValidator
from django.utils import timezone
from django.core.exceptions import ValidationError
# Create your models here.

class User(AbstractUser):
    pass


phone_validator = RegexValidator(regex = r'^\d{8}$', 
                                 message = "phone number must be 8 digits.")

class Specialty(models.Model):
    name = models.CharField(max_length=100, unique=True)
    class Meta:
        verbose_name = "spécialité"
        verbose_name_plural = "spécialités"
        ordering = ["name"]

    def __str__(self):
         return self.name

class Doctor(User):
    license_number = models.CharField(max_length=6, unique=True,
                                      validators=[MinLengthValidator(6)])
    phone = models.CharField(max_length=8, validators=[phone_validator])
    specialties = models.ManyToManyField(Specialty, related_name='doctors')#RElation entre speciality et doctor
    class Meta:
            verbose_name = "médecin"
            verbose_name_plural = "médecins"
            #ordering = ["name"]
    def __str__(self):
             return f"Dr . {self.first_name} {self.last_name}"


national_id_validator = RegexValidator(regex = r'^\d{8}$',
                                       message = "national ID must be 8 digits.")

def validate_past_date(value):
    if value>=timezone.localdate():
        raise ValidationError("Birth date must be in the past.")
class Patient(User):
    national_id = models.CharField(max_length=8, unique=True, 
                                   validators=[national_id_validator])
    phone = models.CharField(max_length=8, unique=True, 
                             validators=[phone_validator])
    birth_date = models.DateField(validators=[validate_past_date])
    #Methode 1
    #birth_date = models.DateField(validators=[validate_past_date])
    #Methode 2
    #birth_date = models.DateField()
    # def clean(self):
    #     super().clean()
    #     if self.birth_date >= timezone.localdate():
    #         raise ValidationError({'birth_date':"Bierth date must be in the past."})

    class Meta:
            verbose_name = "patient"
            verbose_name_plural = "patients"
            #ordering = ["name",]
    def __str__(self):
                 return f"{self.first_name} {self.last_name}"

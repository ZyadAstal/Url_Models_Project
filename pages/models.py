from django.db import models

class Person(models.Model):
    full_name = models.CharField("Full Name", max_length=150)
    university_id = models.CharField("University ID Number", max_length=50, unique=True)
    age = models.PositiveIntegerField("Age")
    date_of_birth = models.DateField("Date of Birth")
    address = models.TextField("Address")
    salary = models.DecimalField("Salary", max_digits=12, decimal_places=2)
    photo = models.ImageField("Photo", upload_to='photos/', null=True, blank=True)

    def __str__(self):
        return f"{self.full_name} ({self.university_id})"

from django.contrib import admin
from .models import Person

@admin.register(Person)
class PersonAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'university_id', 'age', 'date_of_birth', 'salary')
    search_fields = ('full_name', 'university_id', 'address')
    list_filter = ('age',)

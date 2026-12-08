
from django.contrib import admin
from .models import Student

class StudentAdmin(admin.ModelAdmin):
    list_display = ('student_id', 'name', 'email')
    search_fields = ('name', 'email')
    ordering = ('student_id',)

admin.site.register(Student, StudentAdmin)

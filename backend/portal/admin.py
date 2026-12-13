from django.contrib import admin
from .models import StudentProfile, FeeStructure, FeePayment, TimetableItem, SchoolEvent, AcademicGrade

admin.site.register(StudentProfile)
admin.site.register(FeeStructure)
admin.site.register(FeePayment)
admin.site.register(TimetableItem)
admin.site.register(SchoolEvent)
admin.site.register(AcademicGrade)


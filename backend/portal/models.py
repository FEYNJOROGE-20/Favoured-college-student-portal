from django.db import models
from django.contrib.auth.models import User

class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    reg_number = models.CharField(max_length=20, unique=True)
    course_name = models.CharField(max_length=100)
    current_semester = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.user.get_full_name()} ({self.reg_number})"

class FeeStructure(models.Model):
    semester = models.IntegerField(unique=True)
    tuition_fee = models.DecimalField(max_digits=10, decimal_places=2)
    library_fee = models.DecimalField(max_digits=10, decimal_places=2)
    activity_fee = models.DecimalField(max_digits=10, decimal_places=2)

class FeePayment(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2)
    receipt_number = models.CharField(max_length=50, unique=True)
    date_paid = models.DateField(auto_now_add=True)
    payment_method = models.CharField(max_length=50)

class TimetableItem(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    unit_code = models.CharField(max_length=15)
    unit_name = models.CharField(max_length=100)
    day_of_week = models.CharField(max_length=15)
    time_slot = models.CharField(max_length=30)
    room = models.CharField(max_length=20)

class SchoolEvent(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    event_date = models.DateField()

class AcademicGrade(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    unit_code = models.CharField(max_length=15)
    unit_name = models.CharField(max_length=100)
    cat_score = models.IntegerField()
    exam_score = models.IntegerField()
    final_grade = models.CharField(max_length=2)

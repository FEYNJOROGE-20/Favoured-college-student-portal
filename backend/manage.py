# #!/usr/bin/env python
# """Django's command-line utility for administrative tasks."""
# import os
# import sys


# def main():
#     """Run administrative tasks."""
#     os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
#     try:
#         from django.core.management import execute_from_command_line
#     except ImportError as exc:
#         raise ImportError(
#             "Couldn't import Django. Are you sure it's installed and "
#             "available on your PYTHONPATH environment variable? Did you "
#             "forget to activate a virtual environment?"
#         ) from exc
#     execute_from_command_line(sys.argv)


# if __name__ == '__main__':
#     main()
from django.contrib.auth.models import User
from portal.models import StudentProfile, FeeStructure

user = User.objects.create_user(
    username='teststudent',
    password='TestPass123!',
    first_name='Test',
    last_name='Student'
)

StudentProfile.objects.create(
    user=user,
    reg_number='ADM001',
    course_name='Computer Science',
    current_semester=1
)

FeeStructure.objects.create(
    semester=1,
    tuition_fee=40000,
    library_fee=2000,
    activity_fee=1000
)

exit()
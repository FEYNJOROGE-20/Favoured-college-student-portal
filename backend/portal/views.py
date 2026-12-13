# # from django.contrib.auth import authenticate
# # from rest_framework.decorators import api_view
# # from rest_framework.response import Response
# # from rest_framework import status
# # from .models import StudentProfile, FeeStructure, FeePayment, TimetableItem, SchoolEvent, AcademicGrade

# # @api_view(['POST'])
# # def login_user(request):
# #     username = request.data.get('username')
# #     password = request.data.get('password')
# #     user = authenticate(username=username, password=password)

# #     if user is not None:
# #         if hasattr(user, 'studentprofile'):
# #             return Response({"message": "Success", "username": user.username}, status=status.HTTP_200_OK)
# #         return Response({"error": "No Student Profile linked to this user admin account."}, status=status.HTTP_403_FORBIDDEN)
# #     return Response({"error": "Invalid username or password credentials."}, status=status.HTTP_401_UNAUTHORIZED)

# # @api_view(['GET'])
# # def get_portal_data(request):
# #     student = StudentProfile.objects.first()
# #     if not student:
# #         return Response({"error": "No data found. Please add profiles inside Django Admin."}, status=400)

# #     try:
# #         structure = FeeStructure.objects.get(semester=student.current_semester)
# #         total_billed = structure.tuition_fee + structure.library_fee + structure.activity_fee
# #     except FeeStructure.DoesNotExist:
# #         total_billed = 0

# #     payments = FeePayment.objects.filter(student=student)
# #     total_paid = sum(p.amount_paid for p in payments)
# #     fees_balance = total_billed - total_paid

# #     data = {
# #         "student_info": {"name": f"{student.user.first_name} {student.user.last_name}", "reg": student.reg_number, "course": student.course_name, "sem": student.current_semester},
# #         "finances": {"billed": float(total_billed), "paid": float(total_paid), "balance": float(fees_balance)},
# #         "structure": {"tuition": float(structure.tuition_fee if total_billed else 0), "library": float(structure.library_fee if total_billed else 0), "activity": float(structure.activity_fee if total_billed else 0)},
# #         "payments": [{"date": str(p.date_paid), "receipt": p.receipt_number, "amount": float(p.amount_paid), "method": p.payment_method} for p in payments],
# #         "timetable": [{"code": t.unit_code, "name": t.unit_name, "day": t.day_of_week, "time": t.time_slot, "room": t.room} for t in TimetableItem.objects.filter(student=student)],
# #         "events": [{"title": e.title, "desc": e.description, "date": str(e.event_date)} for e in SchoolEvent.objects.all()],
# #         "grades": [{"code": g.unit_code, "name": g.unit_name, "cat": g.cat_score, "exam": g.exam_score, "grade": g.final_grade} for g in AcademicGrade.objects.filter(student=student)]
# #     }
# #     return Response(data)

# from django.contrib.auth import authenticate
# from rest_framework.decorators import api_view, permission_classes
# from rest_framework.permissions import IsAuthenticated
# from rest_framework.authtoken.models import Token
# from rest_framework.response import Response
# from rest_framework import status
# from .models import StudentProfile, FeeStructure, FeePayment, TimetableItem, SchoolEvent, AcademicGrade

# @api_view(['POST'])
# def login_user(request):
#     username = request.data.get('username')
#     password = request.data.get('password')
#     user = authenticate(username=username, password=password)

#     if user is not None:
#         if hasattr(user, 'studentprofile'):
#             # Generate or retrieve a secure tracking session token
#             token, _ = Token.objects.get_or_create(user=user)
#             return Response({
#                 "message": "Success", 
#                 "token": token.key,
#                 "username": user.username
#             }, status=status.HTTP_200_OK)
#         return Response({"error": "This account is a staff/admin login and has no Student Profile linked."}, status=status.HTTP_403_FORBIDDEN)
#     return Response({"error": "Invalid username or password credentials."}, status=status.HTTP_401_UNAUTHORIZED)

# @api_view(['GET'])
# @permission_classes([IsAuthenticated])  # Enforces that a valid token must be provided
# def get_portal_data(request):
#     # Ditch .first() and dynamically find the exact student who logged in!
#     try:
#         student = request.user.studentprofile
#     except StudentProfile.DoesNotExist:
#         return Response({"error": "No Student Profile linked to this account."}, status=400)

#     try:
#         structure = FeeStructure.objects.get(semester=student.current_semester)
#         total_billed = structure.tuition_fee + structure.library_fee + structure.activity_fee
#     except FeeStructure.DoesNotExist:
#         total_billed = 0

#     payments = FeePayment.objects.filter(student=student)
#     total_paid = sum(p.amount_paid for p in payments)
#     fees_balance = total_billed - total_paid

#     data = {
#         "student_info": {"name": f"{student.user.first_name} {student.user.last_name}", "reg": student.reg_number, "course": student.course_name, "sem": student.current_semester},
#         "finances": {"billed": float(total_billed), "paid": float(total_paid), "balance": float(fees_balance)},
#         "structure": {"tuition": float(structure.tuition_fee if total_billed else 0), "library": float(structure.library_fee if total_billed else 0), "activity": float(structure.activity_fee if total_billed else 0)},
#         "payments": [{"date": str(p.date_paid), "receipt": p.receipt_number, "amount": float(p.amount_paid), "method": p.payment_method} for p in payments],
#         "timetable": [{"code": t.unit_code, "name": t.unit_name, "day": t.day_of_week, "time": t.time_slot, "room": t.room} for t in TimetableItem.objects.filter(student=student)],
#         "events": [{"title": e.title, "desc": e.description, "date": str(e.event_date)} for e in SchoolEvent.objects.all()],
#         "grades": [{"code": g.unit_code, "name": g.unit_name, "cat": g.cat_score, "exam": g.exam_score, "grade": g.final_grade} for g in AcademicGrade.objects.filter(student=student)]
#     }
#     return Response(data)

from django.contrib.auth import authenticate
from rest_framework.decorators import (
    api_view,
    permission_classes,
    authentication_classes
)
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication
from rest_framework.authtoken.models import Token
from rest_framework.response import Response
from rest_framework import status

from .models import (
    StudentProfile,
    FeeStructure,
    FeePayment,
    TimetableItem,
    SchoolEvent,
    AcademicGrade
)


@api_view(['POST'])
def login_user(request):
    identifier = request.data.get('username', '').strip()
    password = request.data.get('password', '')

    if not identifier or not password:
        return Response(
            {"error": "Please enter your username and password."},
            status=status.HTTP_400_BAD_REQUEST
        )

    # First check whether the student entered an admission number
    profile = StudentProfile.objects.select_related('user').filter(
        reg_number__iexact=identifier
    ).first()

    if profile:
        username = profile.user.username
    else:
        username = identifier

    # Authenticate the actual Django user
    user = authenticate(
        request,
        username=username,
        password=password
    )

    if user is None:
        return Response(
            {"error": "Invalid username/admission number or password."},
            status=status.HTTP_401_UNAUTHORIZED
        )

    # Ensure the account has a student profile
    try:
        student = user.studentprofile
    except StudentProfile.DoesNotExist:
        return Response(
            {"error": "No Student Profile is linked to this account. Contact the administrator."},
            status=status.HTTP_403_FORBIDDEN
        )

    token, created = Token.objects.get_or_create(user=user)

    return Response({
        "message": "Success",
        "token": token.key,
        "username": user.username,
        "reg_number": student.reg_number
    }, status=status.HTTP_200_OK)


@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def get_portal_data(request):

    try:
        student = request.user.studentprofile
    except StudentProfile.DoesNotExist:
        return Response(
            {"error": "No Student Profile linked to this account."},
            status=status.HTTP_403_FORBIDDEN
        )

    try:
        structure = FeeStructure.objects.get(
            semester=student.current_semester
        )
        total_billed = (
            structure.tuition_fee
            + structure.library_fee
            + structure.activity_fee
        )
    except FeeStructure.DoesNotExist:
        structure = None
        total_billed = 0

    payments = FeePayment.objects.filter(student=student)
    total_paid = sum(p.amount_paid for p in payments)
    fees_balance = total_billed - total_paid

    data = {
        "student_info": {
            "name": f"{student.user.first_name} {student.user.last_name}",
            "reg": student.reg_number,
            "course": student.course_name,
            "sem": student.current_semester
        },
        "finances": {
            "billed": float(total_billed),
            "paid": float(total_paid),
            "balance": float(fees_balance)
        },
        "structure": {
            "tuition": float(structure.tuition_fee) if structure else 0,
            "library": float(structure.library_fee) if structure else 0,
            "activity": float(structure.activity_fee) if structure else 0
        },
        "payments": [
            {
                "date": str(p.date_paid),
                "receipt": p.receipt_number,
                "amount": float(p.amount_paid),
                "method": p.payment_method
            }
            for p in payments
        ],
        "timetable": [
            {
                "code": t.unit_code,
                "name": t.unit_name,
                "day": t.day_of_week,
                "time": t.time_slot,
                "room": t.room
            }
            for t in TimetableItem.objects.filter(student=student)
        ],
        "events": [
            {
                "title": e.title,
                "desc": e.description,
                "date": str(e.event_date)
            }
            for e in SchoolEvent.objects.all()
        ],
        "grades": [
            {
                "code": g.unit_code,
                "name": g.unit_name,
                "cat": g.cat_score,
                "exam": g.exam_score,
                "grade": g.final_grade
            }
            for g in AcademicGrade.objects.filter(student=student)
        ]
    }

    return Response(data)

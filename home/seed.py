import random
from faker import Faker
from .models import *
from django.db.models import Sum
from datetime import date

fake = Faker()


def seed_marks(min_mark=20, max_mark=100):
    students = Student.objects.all()
    subjects = Subject.objects.all()

    for student in students:
        for subject in subjects:
            SubjectMarks.objects.get_or_create(
                student=student,
                subject=subject,
                defaults={"marks": random.randint(min_mark, max_mark)},
            )


def seed_db(n=10):
    departments = list(Department.objects.all())
    existing_count = StudentId.objects.count()

    for i in range(1, n + 1):
        sid_number = existing_count + i
        formatted_id = f"STU-{sid_number:04d}"

        sid = StudentId.objects.create(student_id=formatted_id)

        Student.objects.create(
            Department=random.choice(departments),
            student_id=sid,
            student_name=fake.name(),
            student_email=fake.unique.email(),
            student_age=random.randint(18, 25),
            student_address=fake.address(),
        )


def generate_rank():
    print("called")
    ranks = Student.objects.annotate(total_marks=Sum("studentmarks__marks")).order_by(
        "-total_marks", "-student_age"
    )

    curr_rank = 1
    for rank in ranks:
        StudentRank.objects.create(
            student=rank, student_rank=curr_rank, date_of_generation=date.today()
        )
        curr_rank += 1

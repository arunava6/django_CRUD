from django.shortcuts import render
from django.http import HttpResponse
from .models import *
from django.core.paginator import Paginator
from django.db.models import (
    Q,
    Sum,
)  # Q is used for using OR,AND NOT in queries filtering
from .seed import generate_rank

# Create your views here.


def home(request):
    return HttpResponse("<h1> This is my Home page</h1>")


def get_student(request):

    queryset = Student.objects.all()

    # search with multiple queries.
    if request.GET.get("search"):
        search = request.GET.get("search")
        queryset = queryset.filter(
            Q(student_name__icontains=search)
            | Q(department__department_name__icontains=search)
            | Q(student_email__icontains=search)
        )

    paginator = Paginator(queryset, 15)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    return render(request, "student.html", {"page_obj": page_obj})


def see_marks(request, student_id):
    # generate_rank()
    queryset = SubjectMarks.objects.filter(student__student_id__student_id=student_id)
    total_marks= queryset.aggregate(total_marks=Sum("marks"))

    return render(
        request, "marks.html", {"queryset": queryset, "total_marks":total_marks}
    )



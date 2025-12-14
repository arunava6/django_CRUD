from django.contrib import admin
from .models import *
# Register your models here.

admin.site.register(Department)
admin.site.register(StudentId)
admin.site.register(Student)
admin.site.register(Subject)
admin.site.register(SubjectMarks)

class StudentRankAdmin(admin.ModelAdmin):
    list_display=['student','student_rank','date_of_generation']


admin.site.register(StudentRank,StudentRankAdmin)


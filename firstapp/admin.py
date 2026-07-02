from django.contrib import admin
from .models import Client
from .models import Branch
from .models import Payment
from .models import Call
from .models import Student
from .models import Subject,Subjectwise_students,User

class ClientAdmin(admin.ModelAdmin):
    list_display=(
        "clientid",
        "clientname",
        "domain",
        "hasbranch",
        "login",
        "password",
        "contactname",
        "mobilenum",
        "address",
        "status",
        "created_at",
        "updated_at"
    )


class BranchAdmin(admin.ModelAdmin):
    list_display=(
        "branchid",
        "clientname",
        "branchname",
        "login",
        "password",
        "status",
        "contactname",
        "mobilenum",
        "address",
        "created_at",
        "updated_at"
     )

class PaymentAdmin(admin.ModelAdmin):
    list_display=(
        "paymentid",
       "clientname",
        "branchname",
        "academicyearid",
        "paidon",
        "amount",
        "paidtype",
        "paidby",
        "recievedby",
        "comments",
        "created_at",
        "updated_at"
    )

class CallAdmin(admin.ModelAdmin):
    list_display=(
        "callid",
        "branchname",
        "clientname",
        "callon",
        "subject",
        "calledby",
        "recievedby",
        "status",
        "resolvedby",
        "description",
        "created_at",
        "updated_at"
    )

class StudentAdmin(admin.ModelAdmin):
    list_display=(
        "studentid",
        "studentname",
    )

class SubjectAdmin(admin.ModelAdmin):
    list_display=(
        "Subjectid",
        "Subjectname",
    )


class Subjectwise_studentsAdmin(admin.ModelAdmin):
    list_display=(
        "student_id",
        "subject_id",
    )

class UserAdmin(admin.ModelAdmin):
    list_display=(
        "userId",
        "password",
        "name",
        "userType",

    )


admin.site.register(Client,ClientAdmin)
admin.site.register(Branch,BranchAdmin)
admin.site.register(Payment,PaymentAdmin)
admin.site.register(Call,CallAdmin)
admin.site.register(Student,StudentAdmin)
admin.site.register(Subject,SubjectAdmin)
admin.site.register(Subjectwise_students,Subjectwise_studentsAdmin)
admin.site.register(User,UserAdmin)
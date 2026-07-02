from . import views
from django.urls import path

urlpatterns=(
    path("mypage/",views.displayhtml,name="mypage"),
    path('client/add/', views.addclientfun, name='addclient'),
    path('client/list/', views.clientlistfun, name='clientlist'),
    path('branch/add/', views.branchaddfun, name='addbranch'),
    path('branch/list/', views.branchlistfun, name='branchlist'),
    path('payment/new/', views.paymentaddfun, name='newpayment'),
    path('payment/history/', views.paymentlistfun, name='paymenthistory'),
    path('call/make/', views.addcallfun, name='makecall'),
    path('call/logs/', views.calllistfun, name='calllogs'),
    path("client/delete/<int:rid>/", views.clientdeletefun, name="deleteclient"),
    path("branch/delete/<int:rid>/", views.branchdeletefun, name="deletebranch"),
    path("payment/delete/<int:rid>/", views.paymentdeletefun, name="deletepayment"),
    path("call/delete/<int:rid>/", views.calldeletefun, name="deletecall"),
    path("client/edit/<int:rid>/",views.clienteditfun,name="editclient"),
    path("branch/edit/<int:rid>/",views.brancheditfun,name="editbranch"),
    path("payment/edit/<int:rid>/",views.paymenteditfun,name="editpayment"),
    path("call/edit/<int:rid>/",views.calleditfun,name="editcall"),
    path('branch/client/<int:rid>/', views.clienttobranchfun, name='branch_by_client'),
    path('studentlist/', views.student_list, name='studentlist'),
    path('subjectlist/', views.subject_list, name='subjectlist'),
    path('studentsubjects/<int:rid>/', views.student_subjects, name='studentsubjects'), 
    path('subjectstudents/<int:rid>/', views.subject_student, name='subjectstudents'),
    path('', views.custom_login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
)

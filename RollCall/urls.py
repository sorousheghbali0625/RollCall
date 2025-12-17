from django.contrib.auth.views import LoginView
from django.urls import path, include
from .views import *

app_name = 'RollCall'
urlpatterns = [
    path('home/', HomePageView.as_view(), name='home'),
    path('login/', TeacherLoginView.as_view(), name='login'),
    path('logout/', TeacherLogoutView.as_view(), name='logout'),
    path('class_detail/<str:class_name>/', ClassDetailView.as_view(), name='class_detail'),
    path('rollcall_detail/<str:class_name>/<str:date>/', RollCallDetailView.as_view(), name='rollcall_detail'),
    path('create_rollcall/<str:class_name>/', RollCallCreateView.as_view(), name='create_rollcall'),
]
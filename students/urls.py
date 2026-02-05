from django.urls import path
from .views import *
from rest_framework_simplejwt.views import TokenObtainPairView

urlpatterns = [
    path('',home),
    path('api/students/',students_api),
    path('register',register),
    path('login/', TokenObtainPairView.as_view()),
path('attendance/', mark_attendance),
]

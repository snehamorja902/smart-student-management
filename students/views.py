from django.shortcuts import render,redirect
from django.http import HttpResponse 
# Create your views here.
from .models import *
from .forms import StudentForm
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import permission_classes

@permission_classes([IsAuthenticated])


def home(request):
    data=Student.objects.all()
    return render(request,'students/home.html',{'students':data})

def add(request):
    form= StudentForm(request.POST or None)
    if form.is_valid:
        form.save()
    return render('add.html',{'form':form})

def delete(request):
    Student.objects.get(id==id).delete()
    return redirect('/')

@api_view(['GET','POST'])
def students_api(request):

    if request.method == 'POST':
        Student.objects.create(
            name=request.data['name'],
            age=request.data['age']
        )

    data = Student.objects.all().values()
    return Response(data)


from django.contrib.auth.models import User
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(['POST'])
def register(request):
    User.objects.create_user(
        username=request.data['username'],
        password=request.data['password']
    )
    return Response({"msg":"Registered"})


@api_view(['POST'])
def mark_attendance(request):
    Attendance.objects.create(
       student_id=request.data['student'],
       status=request.data['status']
    )
    return Response({'msg':'Attendance marked'})

@api_view(['POST'])
def mark(request):
    Marks.objects.create(
        student_id=request.data['student'],
        subject=request.data['subject'],
        marks=request.data['marks']
    )
    return Response({'msg':'marks added'})

@api_view(['GET'])
def search(request):
    q=request.GET.get('q')
    data=Student.objects.filter(name__icontains=q).values()
    return Response(data)

from rest_framework.pagination import PageNumberPagination


class MyPagination(PageNumberPagination):
    page_size = 2

@api_view(['GET'])
def student_list(request):

    students = Student.objects.all()

    paginator = MyPagination()
    result = paginator.paginate_queryset(students, request)

    return paginator.get_paginated_response(result)

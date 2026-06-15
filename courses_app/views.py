from django.shortcuts import render,redirect
from django.contrib import messages
from .models import Course,Description

def index(request):
 context={
  'all_courses':Course.objects.all().order_by('-created_at')
 }
 return render(request,'index.html',context)

def create(request):
 if request.method=="POST":
    errors=Course.objects.validation(request.POST)
    if len(errors)>0:
      for key,value in errors.items():
        messages.error(request,value)
      return redirect('/')
    course=Course.objects.create(name=request.POST['name'])
    Description.objects.create(
      content=request.POST['description'],
      course=course
    )
    return redirect('/')
 return redirect('/')
def destroy_confirm(request,course_id):
  context={
    'course':Course.objects.get(id=course_id)
  }
  return render(request,'destroy_confirm.html',context)

def destroy(request,course_id):
  if request.method=="POST":
    Course.objects.get(id=course_id).delete()
    return redirect('/')
  return redirect('/')
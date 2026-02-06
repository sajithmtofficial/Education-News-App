import datetime

from django.core.files.storage import FileSystemStorage
from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
from EducationNewsApp.models import *


def log(request):
    return render(request,"login.html")

def login_post(request):
    username1 = request.POST['username']
    password1 = request.POST['password']
    res=login.objects.filter(username=username1,password=password1)
    if res.exists():
        res=res[0]
        if res.usertype=="admin":
            return HttpResponse("<script>alert('LOGIN SUCCESS');window.location='/home_page'</script>")
    return HttpResponse("<script>alert('login unsuccess');window.location='/'</script>")

def add_notification(request):
    return render(request,"admin/add_notification.html")

def add_notification_post(request):
    title1 = request.POST['title']
    notification1 = request.POST['notification']
    file1 = request.FILES['file']
    type1 = request.POST['type']
    d=datetime.datetime.now().strftime("%y%m%d-%H%M%S")
    obj=notification()
    fs=FileSystemStorage()
    fs.save(r"C:\Users\jobin\PycharmProjects\EducationNew\EducationNewsApp\static\\"+d+".pdf",file1)
    path="/static/"+d+".pdf"
    obj.date=datetime.datetime.now()
    obj.notification=notification1
    obj.file=path
    obj.type=type1
    obj.title=title1
    obj.LOGIN_id = 1
    obj.save()
    return HttpResponse("<script>alert('Addition successful');window.location='/view_notification';</script>")

def change_password(request):
    return render(request, "admin/change_password.html")

def change_password_post(request):
    current_ps = request.POST['current_password']
    new_ps = request.POST['new_password']
    confirm_ps = request.POST['confirm_password']
    return HttpResponse("Password changed")

def edit_notification(request,id):
    data=notification.objects.get(id=id)
    return render(request, "admin/edit_notification.html",{"data":data})

def edit_notification_post(request):
    edit_title = request.POST['title']
    edit_notification = request.POST['notification']
    edit_file = request.POST['file']
    edit_type = request.POST['type']

    return HttpResponse("Successfully edited")

def home_page(request):
    return render(request, "admin/home_page.html")

def view_feedback(request):
    data = feedback.objects.all()
    return render(request, "admin/view_feedback.html",{'data':data})

def view_notification(request):
    data = notification.objects.all()
    return render(request, "admin/view_notification.html",{"data":data})

def view_institution(request):
    data = institution.objects.filter(LOGIN__usertype='pending')
    return render(request, "admin/view_institution.html", {"data":data})

def view_user(request):
    data = user.objects.all()
    return render(request, "admin/view_users.html",{"data":data})

def view_verified_institution(request):
    data = institution.objects.filter(LOGIN__usertype='institution')
    return render(request,"admin/view_verified_institution.html",{"data":data})

def delete_notification(request,id):
    notification.objects.get(id=id).delete()
    return HttpResponse("<script>alert('Removed');window.location='/view_notification'</script>")

def approve(request,id):
    login.objects.filter(id=id).update(usertype='institution')
    return HttpResponse("Approved")

def reject(request,id):
    login.objects.filter(id=id).update(usertype='reject')
    return HttpResponse("Rejected")

def search_post(request):
    return HttpResponse("x")
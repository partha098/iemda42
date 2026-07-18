from django.shortcuts import render,redirect
from django.http import HttpResponse,JsonResponse

from django.db import connections

def home(request):

    n="Partha Koley"
    e="p@gmail.com"
    return render(request,"homepage.html",{"name":n,"email":e})


def about(request):
    return HttpResponse("About GENAI")

def insstd(request):
    cursor=connections['default'].cursor()
    name=request.POST['name']
    phone=request.POST['phone']
    gender=request.POST['gender']
    stream=request.POST['stream']
    simg=request.FILES['simg']
    with open("static/std_img/"+simg.name, "wb+") as destination:
        for chunk in simg.chunks():
            destination.write(chunk)

    ins="INSERT INTO students SET sname='"+str(name)+"',phone='"+str(phone)+"',gender='"+str(gender)+"',sstream='"+str(stream)+"',simg='"+str(simg.name)+"'"  
    cursor.execute(ins)      
    return redirect("/liststudents/")


def liststudents(request):
    cursor=connections['default'].cursor()
    sql="SELECT * FROM students"
    cursor.execute(sql)
    std=cursor.fetchall()

    return render(request,"liststd.html",{"students":std})


def delstd(request):
    cursor=connections['default'].cursor()
    id=request.GET['id']
    dels="DELETE FROM students WHERE sid='"+str(id)+"'"
    cursor.execute(dels)
    return redirect("/liststudents/")


def updsts(request):
    cursor=connections['default'].cursor()
    name=request.GET['name']
    cl="UPDATE students SET status=''"  
    cursor.execute(cl) 
    ins="UPDATE students SET status='active' WHERE sname='"+name+"'"  
    cursor.execute(ins) 
    data = {
        "message": "Detected"
    }
    
    return JsonResponse(data)



def activestudents(request):
    cursor=connections['default'].cursor()
    sql="SELECT * FROM students WHERE status='active'"
    cursor.execute(sql)
    std=cursor.fetchall()

    return render(request,"activestudents.html",{"students":std})
from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
# Create your views here.

def user_login(request):
    if request.method == "POST":
        uname = request.POST.get("username")
        pwd = request.POST.get("password")

        user = authenticate(request , username=uname , password=pwd)

        if user:
            login(request,user)
            request.session['sessname']=user.username
            return redirect("dashboard")
        else:
            error="Invalid username or password"
            d={'error':error}
            return render(request,"login.html",d)
    return render(request,"login.html")

@login_required(login_url='/login/')
def dashboard(request):
    sessname = request.session.get('sessname',request.user.username)
    d={"sessname":sessname}
    return render(request,'dashboard.html',d)

def user_logout(request):
    del request.session['sessname']
    logout(request)
    request.session.flush()
    return redirect('login')


        

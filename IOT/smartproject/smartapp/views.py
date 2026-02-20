from django.shortcuts import render

# Create your views here.
def openingpage(request):
    return render(request,'openingpage.html')

def login(request):
    return render(request, 'loginpage.html')


def signup(request):
    return render(request, 'signup.html')


def dashboard(request):
    return render(request, 'dashboard1.html')

def forgotpass(request):
    return render(request,'forgotpass.html')

def about(request):
    return render(request, 'aboutpage.html')
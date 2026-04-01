from django.shortcuts import render,HttpResponse,redirect
from . forms import RegisterForm
from django.contrib.auth import authenticate,login,logout


# Create your views here.
def home(request):
    return render(request, "index.html")

def register_view(request):

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
        else:
            print(form.errors)
        
    else:
        form = RegisterForm()
    
    return render(request, "register.html",{'form': form})
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username = username, password = password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            print("Invalid Credentials")
            return render(request, "login.html")

        print(username,password)


    return render(request, "login.html")

def logout_view(request):
    logout(request)
    return redirect('login')


def delete_task(request,id):
    return HttpResponse("Deleted")
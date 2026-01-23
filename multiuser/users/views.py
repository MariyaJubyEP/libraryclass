from django.shortcuts import render,redirect



from django.views import View

# Home page
class Home(View):
    def get(self, request):
        return render(request, 'home.html')

from users.forms import SignupForm
class Register(View):
    def post(self,request):
        form_instance=SignupForm(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('users:home')


    def get(self,request):
        form_instance=SignupForm()
        context={'form':form_instance}

        return render(request, 'register.html',context)

from django.views import View
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login, authenticate, logout
from users.forms import LoginForm


class Userlogin(View):
    def post(self,request):
        form_instance=LoginForm(request.POST)
        if form_instance.is_valid():
            data=form_instance.cleaned_data
            print(data)
            u=data['username']
            p=data['password']
            user=authenticate(username=u,password=p)
            if user and user.is_superuser==True:
                login(request,user)
                return redirect('users:adminhome')
            elif user and user.role=="student":
                login(request,user)
                return redirect('users:studenthome')
            elif user and user.role=="teacher":
                login(request,user)
                return redirect('users:teacherhome')
            else:
                messages.error(request, "Invalid User Credinitials")
            return redirect('users:userlogin')
        return render(request, 'userlogin.html', {'form': form_instance})

    def get(self, request):
        form_instance = LoginForm()
        context = {'form': form_instance}
        return render(request, 'userlogin.html', context)

class Userlogout(View):
        def get(self, request):
            logout(request)
            return redirect('users:userlogin')


class AdminHome(View):
    def get(self, request):
        return render(request, 'adminhome.html')

class StudentHome(View):
    def get(self, request):
        return render(request, 'studenthome.html')

class TeacherHome(View):
    def get(self, request):
        return render(request, 'teacherhome.html')
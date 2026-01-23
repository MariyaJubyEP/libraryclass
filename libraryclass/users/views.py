from django.contrib.auth import authenticate
from django.http import HttpResponse
from django.shortcuts import render,redirect

# Create your views here.
# def register(request):
#     return HttpResponse("register")
#
# def userlogin(request):
#     return HttpResponse("login")
#
# def userlogout(request):
#     return HttpResponse("logout")

# def register(request):
#     return render(request,'register.html')
# def userlogin(request):
#     return render(request,'userlogin.html')
# def userlogout(request):
#     return redirect('users:userlogin')



from django.views import View
from users.forms import SignupForm

# from libraryclass.users.forms import LoginForm


class Register(View):
    def post(self,request):
        form_instance=SignupForm(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('users:userlogin')
    def get(self,request):
        form_instance=SignupForm()
        context={'form':form_instance}

        return render(request, 'register.html',context)

from django.contrib import messages
from users.forms import LoginForm
from django.contrib.auth import login,authenticate,logout
class Userlogin(View):
    def post(self,request):
        form_instance=LoginForm(request.POST)
        if form_instance.is_valid():
            data=form_instance.cleaned_data
            print(data)
            u=data['username']
            p=data['password']
            user=authenticate(username=u,password=p)
            if user:
                login(request,user)
                return redirect('books:home')
            else:
                messages.error(request, "Invalid User Credinitials")
            return redirect('users:userlogin')


    def get(self,request):
        form_instance=LoginForm()
        context={'form':form_instance}
        return render(request, 'userlogin.html',context)

class Userlogout(View):
    def get(self, request):
        logout(request)
        return redirect('users:userlogin')


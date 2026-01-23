from django.http import HttpResponse
from django.shortcuts import render, redirect


# Create your views here.
# def home(request):
#     return HttpResponse("Welcome to home page")
#
# def addbooks(request):
#     return HttpResponse("addbooks")
#
# def viewbooks(request):
#     return HttpResponse("viewbooks")

# def home(request):
#     return render(request,'home.html')

from django.views import View
class Home(View):
    def get(self,request):
        return render(request, 'home.html')



from books.forms import AddbooksForm
from books.models import Books
# def addbooks(request):
#     if (request.method == "GET"):
#         form_instance = AddbooksForm()
#         context = {'form': form_instance}
#         return render(request,'addbooks.html',context)
#     if (request.method == "POST"):
#         # print(request.POST)
#         form_instance = AddbooksForm(request.POST,request.FILES)
#         if (form_instance.is_valid()):
#
#             # data = form_instance.cleaned_data
#             # b = Books.objects.create(**data)
#             # b.save()
#     #         print(data)
#             form_instance.save()
#             return redirect('books:viewbooks')

class Addbooks(View):
    def get(self,request):
        form_instance = AddbooksForm()
        context = {'form': form_instance}
        return render(request, 'addbooks.html', context)
    def post(self,request):
        form_instance = AddbooksForm(request.POST, request.FILES)
        if (form_instance.is_valid()):
            form_instance.save()
            return redirect('books:viewbooks')


# def viewbooks(request):
#     b=Books.objects.all()
#     print(b)
#     context={'employee':b}
#     return render(request,'viewbooks.html',context)


class Viewbooks(View):
    def get(self, request):
        b = Books.objects.all()
        print(b)
        context = {'books': b}
        return render(request, 'viewbooks.html', context)


# def details(request,i):
#     if(request.method == "GET"):
#         b=Books.objects.get(id=i)
#         context={'book':b}


class Details(View):
    def get(self,request,i):
        b = Books.objects.get(id=i)
        context = {'book': b}

        return render(request,'details.html',context)



# def delete(request,i):
#     if(request.method == "GET"):
#         b=Books.objects.get(id=i)
#         b.delete()
#         return redirect('employee:viewbooks')

class Delete(View):
    def get(self,request,i):
        b = Books.objects.get(id=i)
        b.delete()
        return redirect('books:viewbooks')




# def edit(request,i):
#     if (request.method == "POST"):
#         b = Books.objects.get(id=i)
#         form_instance = AddbooksForm(request.POST,request.FILES,instance=b)
#         if (form_instance.is_valid()):
#
#
#             form_instance.save()
#             return redirect('employee:viewbooks')
#
#     if (request.method == "GET"):
#         b = Books.objects.get(id=i)
#         form_instance = AddbooksForm(instance=b)
#         context = {'form': form_instance}
#         return render(request, 'edit.html', context)


class Edit(View):
    def post(self,request,i):
        b = Books.objects.get(id=i)
        form_instance = AddbooksForm(request.POST, request.FILES, instance=b)
        if (form_instance.is_valid()):
            form_instance.save()
            return redirect('books:viewbooks')
    def get(self,request,i):
        b = Books.objects.get(id=i)
        form_instance = AddbooksForm(instance=b)
        context = {'form': form_instance}
        return render(request, 'edit.html', context)





from django.db.models import Q
# def search(request):
#     if (request.method == "GET"):
#         query=request.GET['q']
#         print(query)
#         if query:
#             b=Books.objects.filter(Q(title__icontains=query)|
#                                    Q(author__icontains=query))
#             context={'books':b,'query': query}
#         return render(request,'search.html',context)

class Search(View):
    def get(self,request):
        query = request.GET['q']
        print(query)
        if query:
            b = Books.objects.filter(Q(title__icontains=query) |
                                     Q(author__icontains=query))
            context = {'books': b, 'query': query}
        return render(request, 'search.html', context)

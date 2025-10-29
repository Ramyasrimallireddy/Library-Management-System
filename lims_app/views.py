from django.shortcuts import render
from django.contrib import admin
from django.http import HttpResponse
from django.shortcuts import render,redirect
from .models import *



# Create your views here.
def home(request):
    return render(request,"home.html",context={"current_tab":"home"})
def readers(request):
    return render(request,"readers.html",context={"current_tab":"readers"})
def shopping(request):
    return HttpResponse("welcome to shopping")
def save_student(request):
    student_name = request.POST['student_name']
    return render(request,"welcome.html",context={'student_name':student_name})
def readers_tab(request):
    if request.method == "GET":
        readers = reader.objects.all()
        return render(request, "readers.html",
                      context={"current_tab": "readers",
                               "readers": readers}
                      )
    else:
        query = request.POST.get('query', '')  
        readers = reader.objects.raw('SELECT * FROM lims_app_reader WHERE reader_name LIKE %s', ['%' + query + '%'])
        return render(request, "readers.html",
                      context={"current_tab": "readers",
                               "readers": readers, "query": query}
                      )




    
def save_reader(request):
    reader_item = reader(reference_id=request.POST['reader_ref_id'],
                         reader_name=request.POST['reader_name'],
                         reader_contact=request.POST['reader_contact'],
                         reader_address=request.POST['address'],
                         active=True)
    reader_item.save()
    return redirect('/readers')

#create books model
def books(request):
    return render(request,"books.html",context={"current_tab":"books"})

#create bag model
def bags(request):
    return render(request,"bag.html",context={"current_tab":"bags"})

#create returns model
def returnsbook(request):
    return render(request,"returns.html",context={"current_tab":"returnsbook"})

#books function add
def addbooks_tab(request):
    addbook=addbooks.objects.all()
    return render(request,"books.html",context={"current_tab":"addbook","addbook":addbook})
  
def books(request):
    addbook = addbooks.objects.all()  
    return render(request, "books.html", context={"current_tab": "books", "addbook": addbook})
def backbooks_tab(request):
    backbookreturn = backbooks.objects.all()  # Get all returned books
    return render(request, "returns.html", context={"current_tab":"backbookreturn"})

def booksr(request):
    booksreturned=backbooks.objects.all()
    return render(request,"returns.html",context={"current_tab":"booksr" , "booksreturned":booksreturned})
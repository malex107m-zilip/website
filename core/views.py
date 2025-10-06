from django.shortcuts import render, HttpResponse
from datetime import datetime
from core.models import Contact

# Create your views here.
def index(request):
    context = {
        "variable" : "this is sent name",
    }
    return render(request, "index.html", context)
    # return HttpResponse("This is homepage")

def about(request):
    return render(request, "about.html")
    #return HttpResponse("This is about")

def services(request):
    return render(request, "services.html")
    #return HttpResponse("this is services")
def contact(request):
    if request.method == "POST":
        Contact.objects.create(
            name=request.POST.get("name", ""),
            email=request.POST.get("email", ""),
            phone=request.POST.get("phone", ""),
            message=request.POST.get("message", "")
        )
        return render(request, "success.html")
    return render(request, "contact.html")
    #return HttpResponse("this is contact")


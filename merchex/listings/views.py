from django.http import HttpResponse
from django.shortcuts import render
from listings.models import Band,Listing

# Create your views here.
def hello(request):
    bands=Band.objects.all()
    return render(request,"listings/hello.html",{"bands":bands})

def about(request):
    return render(request,"listings/about.html")

def article_list(request):
    listings=Listing.objects.all()
    return render(request,"listings/article.html",{'listings':listings})
def contact_us(request):
    return render(request,"listings/contact.html")

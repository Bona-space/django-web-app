from django.http import HttpResponse
from django.shortcuts import render
from listings.models import Band,Listing

# Create your views here.
def band_list(request):
    bands=Band.objects.all()
    return render(request,"listings/Band_list.html",{"bands":bands})

def band_detail(request,pk):
    band=Band.objects.get(pk=pk)
    return render(request,"listings/band_detail.html",
                  {'band':band})

def about(request):
    return render(request,"listings/about.html")

def article_list(request):
    listings=Listing.objects.all()
    return render(request,"listings/article.html",{'listings':listings})
def article_detail(request,pk):
    listing=Listing.objects.get(pk=pk)
    return render(request,"listings/article_detail.html",{'listing':listing})
def contact_us(request):
    return render(request,"listings/contact.html")

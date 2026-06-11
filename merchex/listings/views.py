from django.http import HttpResponse
from django.shortcuts import redirect, render
from listings.models import Band,Listing
from listings.forms import ContactUsForm,BandForm,ListingForm
from django.core.mail import send_mail



# ===================== BAND CRUD  ============================================

def band_list(request):
    bands=Band.objects.all()
    return render(request,"listings/Band_list.html",{"bands":bands})


def band_detail(request,pk):
    band=Band.objects.get(pk=pk)
    return render(request,"listings/band_detail.html",
                  {'band':band})

def band_add(request):
    if request.method=='POST':
        form=BandForm(request.POST)
        if form.is_valid():
            band=form.save() 
            return redirect('band-detail',band.pk)
    else:
        form=BandForm()
            
    return render(request,"listings/band-add.html",{"form":form})
def band_change(request,pk):
    band=Band.objects.get(pk=pk)

    if request.method=="POST":
      form=BandForm(request.POST,instance=band)
      if form.is_valid():
          form.save()
          return redirect('band-detail',band.pk)
    else:
      form=BandForm(instance=band)
    return render(request,'listings/band-change.html',
                                      {'form':form})
def band_delete(request,pk):
    band=Band.objects.get(pk=pk)
    if request.method=='POST':
        band.delete()
        return redirect('band-list')
    return render(request,"listings/band-delete.html",{'band':band})

# ====================== LISTING CRUD =================

def article_list(request):
    listings=Listing.objects.all()
    return render(request,"listings/article.html",{'listings':listings})

def article_detail(request,pk):
    listing=Listing.objects.get(pk=pk)
    return render(request,"listings/article_detail.html",{'listing':listing})
def article_add(request):
    if request.method=="POST":
     form=ListingForm(request.POST)
     if form.is_valid():
         listing=form.save()
         return redirect('article-detail',listing.pk)
    else:
        form=ListingForm()

    return render(request,"listings/article-add.html",
                                    {'form':form})
def article_change(request,pk):
    article=Listing.objects.get(pk=pk)
    if request.method=="POST":
       form=ListingForm(request.POST,instance=article)
       if form.is_valid():
           form.save()
           return redirect('article-detail',article.pk)
    else:
        form=ListingForm(instance=article)
    return render(request,"listings/article-change.html",
                                          {'form':form})

def article_delete(request,pk):
    article=Listing.objects.get(pk=pk)
    if request.method=="POST":
        article.delete()
        return redirect('article-list')
    return render(request,"listings/article-delete.html",
                                            {'article':article})




# =====================  CONTACT & INFO  =============

def contact_us(request):
    if request.method=="POST":
        form=ContactUsForm(request.POST)

        if form.is_valid():
            send_mail( 
            subject=f'message from {form.cleaned_data["name"]or "anonyme"} via merchex contactform',
            message=form.cleaned_data['message'],
            from_email=form.cleaned_data['email'],
            recipient_list=['admin@merchex.xyz'],
                )
        return redirect('mail-send')
    else:
        form=ContactUsForm()
    return render(request,"listings/contact.html",{'form':form})

def about(request):
    return render(request,"listings/about.html")

def mail_send(request):
    return render(request,'mail-send.html')

 # =================== AUTHENTICATION===================================
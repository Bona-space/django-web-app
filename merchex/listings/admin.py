from django.contrib import admin
from listings.models import Band,Listing

# Register your models here.
@admin.register(Band)
class BandAdim(admin.ModelAdmin):
    list_display=['name','year_formed','gerne']

@admin.register(Listing)
class ListingAdmin(admin.ModelAdmin):
    list_display=['title','description','sold','year','type','band']
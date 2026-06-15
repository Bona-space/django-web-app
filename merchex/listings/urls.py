from django.contrib import admin

from django.urls import path,include
from listings.views import BandViewSet,ListingViewSet,AdminBandListViewSet
from rest_framework import routers


router=routers.SimpleRouter()
router.register('band',BandViewSet,basename='band')
router.register('article',ListingViewSet,basename='article')
router.register('admin/category',AdminBandListViewSet,basename='admin-category')

urlpatterns=[

path('api-auth/',include('rest_framework.urls')),
path('api/',include(router.urls))



]



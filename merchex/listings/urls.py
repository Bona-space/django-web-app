from django.contrib import admin

from django.urls import path,include
from listings.views import BandViewSet,ListingViewSet,AdminBandListViewSet
from rest_framework import routers
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView


router=routers.SimpleRouter()
router.register('band',BandViewSet,basename='band')
router.register('article',ListingViewSet,basename='article')
router.register('admin/category',AdminBandListViewSet,basename='admin-category')

urlpatterns=[

path('api-auth/',include('rest_framework.urls')),
path('api/token/',TokenObtainPairView.as_view(),name='token_obtain_pair'),
path('api/token/refresh/',TokenRefreshView.as_view(),name='token_refresh'),
path('api/',include(router.urls))



]



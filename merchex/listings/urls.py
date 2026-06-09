from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views


urlpatterns=[
path('bands/',views.band_list,name="band-list"),
path('bands/<int:pk>/',views.band_detail,name='band-detail'),
path('about-us/',views.about,name="about-us"),
path('article-list/',views.article_list,name="article-list"),
path('article-list/<int:pk>/',views.article_detail,name="article-detail"),
path("contact-us/",views.contact_us,name="contact-us")

]



from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views


urlpatterns=[
path('hello/',views.hello,name="hello"),
path('about-us',views.about,name="about-us"),
path('article-list',views.article_list,name="article-lst"),
path("contact-us",views.contact_us,name="contact-us")

]



from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views


urlpatterns=[
path('bands/',views.band_list,name="band-list"),
path('bands/<int:pk>/',views.band_detail,name='band-detail'),
path('bands/add/',views.band_add,name="band-add"),
path('bands/<int:pk>/change/',views.band_change,name='band-change'),
path('bands/<int:pk>/delete/',views.band_delete,name='band-delete'),

path('article-list/',views.article_list,name="article-list"),
path('article-list/<int:pk>/',views.article_detail,name="article-detail"),
path('article/add/',views.article_add,name='article-add'),
path('article-list/<int:pk>/change/',views.article_change,name="article-change"),
path('article-list/<int:pk>/delete/',views.article_delete,name="article-delete"),

path("contact-us/",views.contact_us,name="contact-us"),
path('about-us/',views.about,name="about-us"),
path("mail-send/",views.mail_send,name='mail-send')

]



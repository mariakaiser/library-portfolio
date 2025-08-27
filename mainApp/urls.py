from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('shop/', views.shop, name='shop'),
    path('contactUs/', views.contactUs, name='contactUs'),
    path('home', views.home, name='home'),
    path('bookPage/<slug:slug>/', views.bookPage, name='bookPage'),
    path('search/', views.search, name='search'),
    path('authorFilter/', views.authorF, name='authorFilter'),
    path('pubFilter/', views.pubF, name='pubFilter'),
    path('langFilter/', views.langF, name='langFilter'),
    path('catFilter/', views.catF, name='catFilter'),

    ]

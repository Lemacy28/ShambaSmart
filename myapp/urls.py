from django.contrib import admin
from django.urls import path
from  .import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('market/', views.market, name='market'),
    path('fertilizer/', views.fertilizer, name='fertilizer'),
    path('pesticides/', views.pesticides, name='pesticides'),
    path('weather/', views.weather, name='weather'),
    path('finance/', views.finance, name='finance'),
    path('equipment/', views.equipment, name='equipment'),
    path('soil/', views.soil, name='soil'),
    path('crops/',views.crops, name='crops')
]

from django.urls import path
from .views import *
from . import views
from django.urls import re_path

from django.contrib import admin

urlpatterns = [
    # path('admin/', admin.site.urls),
    path('apply/', views.index, name="apply1"),
    path('adminmenu/', views.adminmenu, name="adminmenu"),
   #path('', views.application_save_view, name='apply')
    re_path(r'^.*\.*',views.application_save_view, name='apply'),
]

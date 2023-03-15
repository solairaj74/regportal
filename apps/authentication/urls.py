# -*- encoding: utf-8 -*-
"""
Copyright (c) 2019 - present AppSeed.us
"""

from django.urls import include, path
from .views import login_view, register_user, activate, returnCaptcha
from django.contrib.auth.views import LogoutView
from apply.views import application_save_view, fetch_cities,downloadman

urlpatterns = [
    path('login/', login_view, name="login"),
    path('', register_user, name="register"),
    path('activate/<uidb64>/<token>', activate, name='activate'),
    path("logout/", LogoutView.as_view(), name="logout"),
    path('addman/', application_save_view, name='addman'),
    path('getcity/', fetch_cities, name='getcity'),
    path('captcha/', include('captcha.urls')),
    path('refreshcaptcha', returnCaptcha, name="refreshcaptcha"), 
    path('downloadman/',downloadman,name='downloadman'),
]

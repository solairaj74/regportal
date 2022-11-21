# -*- encoding: utf-8 -*-
"""
Copyright (c) 2019 - present AppSeed.us
"""

from django.urls import path
from .views import login_view, register_user, activate
from django.contrib.auth.views import LogoutView
from apply.views import applicationSaveView

urlpatterns = [
    path('login/', login_view, name="login"),
    path('register/', register_user, name="register"),
    path('activate/<uidb64>/<token>', activate, name='activate'),
    path("logout/", LogoutView.as_view(), name="logout"),
    path('addman/', applicationSaveView, name='addman')
]

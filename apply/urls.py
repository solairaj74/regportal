from django.urls import path

from . import views
from django.contrib import admin

urlpatterns = [
    # path('admin/', admin.site.urls),
    path('apply/', views.index, name="apply1"),
    path('register/', views.application_save_view, name='apply')
]

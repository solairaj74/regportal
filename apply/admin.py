from django.contrib import admin
from .models import Application,Subjects,SurveyDetails,Doctors_list
# Register your models here.

# admin.site.register(City)
# admin.site.register(State)
admin.site.register(Application)
admin.site.register(Subjects)
admin.site.register(Doctors_list)


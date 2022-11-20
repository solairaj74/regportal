from django.shortcuts import render
from django.http import HttpResponse
from . import forms, models
import datetime

# Create your views here.


def index(request):
    print('sample')
    now = datetime.datetime.now()
    html = "<html><head><title>Apply Home</title></head><body>It is now %s.</body></html>" % now
    return HttpResponse(html)


def fetch_states_list(request):
    if request.method == "GET":
        states_info = models.State.objects.all().values('state_name', 'short_code')


def applicationSaveView(request):
    if request.method == "GET":
        context = {}
        context['form'] = forms.ApplicationForm()

        # if request.device.is_mobile:
        #     return render(request, 'mobile_application.html', context)
        # else:
        
        print(request)
            

        return render(request, 'application.html', context)
    elif request.method == "POST":
        form = forms.ApplicationForm(request.POST)
        
        print(form.is_valid())

        if form.is_valid():
            form_data = form.save()
            context = {}
            context['form'] = form_data

            # return render(request, 'success.html', context)
            return render(request, 'application.html', context)
            
        else:
            context = {}
            return render(request, 'application.html', context)

    else:
        return HttpResponse(request, htmlErrorCode)

import datetime
import json 

from django.http import HttpResponse, JsonResponse
from django.shortcuts import redirect, render


from . import forms
from .models import State, City

# Create your views here.


htmlErrorCode = """
    <html>
    <head>
    <title>
    Error
    </title>
    </head>
    <body style='text-align: center; vertical-align: center;'>
    Invalid request Type
    </body>
    </html>
    """


def index(request):
    print('sample')
    now = datetime.datetime.now()
    html = "<html><head><title>Apply Home</title></head><body>It is now %s.</body></html>" % now
    return HttpResponse(html)


def fetch_states_list(request):
    if request.method == "POST":
        states_info = State.objects.all().values()

def fetch_cities(request):
    if request.method == "POST":
        request_body = json.loads(request.body)

        # print(type(request_body))
        # print(request_body)
        state_id = request_body['state']

        selected_center_id_list = request_body['cities']

        if state_id != None and selected_center_id_list!=None:
            center_list_primary = City.objects.filter(state_id = state_id).exclude(id__in=selected_center_id_list).values('id', 'city_name', 'state_id')
            # center_list = center_list_primary.exclude(id__in)


            return JsonResponse(list(center_list_primary), safe=False)
        else:
            return JsonResponse([], safe=False)
    else: 
        print("empty")
        return JsonResponse([], safe=False)

def test_method(state_id, selected_center_id_list):
    if state_id != None and selected_center_id_list!=None:
        center_list_primary = City.objects.filter(state_id = state_id).exclude(id__in=selected_center_id_list).values('id', 'city_name', 'state_id')
        # center_list = center_list_primary.exclude(id__in)
        return center_list_primary
    else: 
        return []

def fetch_state_name(state_id):
    print("filter state ", state_id)
    state_name = State.objects.filter(id=state_id).values('id', 'state_name')
    print(state_name)

    return state_name[0]

def fetch_city_name(city_id):
    print("filter city ", city_id)
    city_name = City.objects.filter(id=city_id).values('id', 'city_name')
    print(city_name)

    return city_name[0]

def application_save_view(request):
    print(request.user.email)
    if request.method == "GET":
        context = {'form': forms.ApplicationForm(initial={'email_id': request.user.email})}

        return render(request, 'application.html', context)
    elif request.method == "POST":
        form = forms.ApplicationForm(request.POST)

        # print()

        print("form is save")
        # print(form.is_valid())

        context = {}

        if form.is_valid():
            form_data = form.save(commit=False)
            form_data.email_id = request.user.email            
            form_data.save()
            
            return redirect('addman')

        else:
            for field in form.errors:
                form[field].field.widget.attrs['class'] += ' is-invalid'
            # print(context)

            return render(request, 'application.html', {"form": form})
        
        
    else:
        return HttpResponse(request, htmlErrorCode)

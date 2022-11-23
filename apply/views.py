import datetime
import json

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render


from . import forms
from .models import State, City, Application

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

        if state_id != None and selected_center_id_list != None:
            center_list_primary = City.objects.filter(state_id=state_id).exclude(
                id__in=selected_center_id_list).values('id', 'city_name', 'state_id')
            # center_list = center_list_primary.exclude(id__in)

            return JsonResponse(list(center_list_primary), safe=False)
        else:
            return JsonResponse([], safe=False)
    else:
        print("empty")
        return JsonResponse([], safe=False)


def test_method(state_id, selected_center_id_list):
    if state_id != None and selected_center_id_list != None:
        center_list_primary = City.objects.filter(state_id=state_id).exclude(
            id__in=selected_center_id_list).values('id', 'city_name', 'state_id')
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

        if request.user.email != None and Application.objects.filter(email_id=request.user.email).exists():
            submitted_info = Application.objects.filter(email_id=request.user.email).values(
                "applicant_name",
                "date_of_birth",
                "gender",
                "contact_number",
                "email_id",
                'ppo_number',
                'aadhaar_last',
                "highest_qualification",
                "state_choice_1",
                "city_choice_1",
                "state_choice_2",
                "city_choice_2",
                "state_choice_3",
                "city_choice_3",
                'signal_regiment',
                'comfortable_windows',
                'terminal_linux',
                'cbt_familiar',
                'network_config',
                'office_work',
                'travel_willing',
                'is_pwd',
                'has_laptop',
                'was_examiner',
            )[0]

            print(request.user.email)
            print("here")
            # print(submitted_info)

            data = {}

            for key,val in submitted_info.items():
                if key in ["state_choice_1", "state_choice_2", "state_choice_3"]:
                    state_name = State.objects.filter(id=val).values("state_name")[0]
                    data[key] = state_name['state_name']

                elif key in ["city_choice_1", "city_choice_2", "city_choice_3"]:
                    city_name = City.objects.filter(id=val).values('city_name')[0]
                    # print(city_name)
                    data[key] = city_name['city_name']
                
                elif key == "date_of_birth":
                    data[key] = val.strftime("%b %d, %Y")

                else:
                    data[key] = val

            context = {
                "info": data
            }

            # print(data)

            return render(request, 'preapplied_preview.html', context)
        else:
            context = {'form': forms.ApplicationForm(
                initial={'email_id': request.user.email})}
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
            user_profile = UserProfile.objects.get(email_id=request)

            form_data.save()

            # for field in form:
            #     if field.errors != "" and field.errors != None:
            #         # print("name" ,field.name)
            #         if field.name in ['state_choice_1', 'state_choice_2', 'state_choice_3']:
            #             context[field.name] = fetch_state_name(field.value())
            #         elif field.name in ['city_choice_1', 'city_choice_2', 'city_choice_3']:
            #             context[field.name] = fetch_city_name(field.value())
            #         else:
            #             context[field.name] = field.value()

            # print(context)

            # # return render(request, 'success.html', context)
            # return render(request, 'application_preview.html', {"form": context})

        else:
            for field in form.errors:
                form[field].field.widget.attrs['class'] += ' is-invalid'
            # print(context)

            return render(request, 'application.html', {"form": form})
    else:
        return HttpResponse(request, htmlErrorCode)

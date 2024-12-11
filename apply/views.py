import datetime
import json
import xlrd
from django.http import HttpResponse, JsonResponse
from django.shortcuts import redirect, render
from django.contrib import messages

from . import forms
from .models import Application,User,Subjects,User_Roles,SurveyDetails,Doctors_list

from apps.authentication.views import send_registration_success_email
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View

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

@login_required(login_url="/login/")
def application_save_view(request):
    is_doctor = False
    emailids = Doctors_list.objects.values_list('email_id', flat=True)
    if request.user.email in emailids:
        is_doctor = True
    if request.method == "GET":

        if request.user.email != None and Application.objects.filter(email_id=request.user.email).exists():
            submitted_info = Application.objects.filter(email_id=request.user.email).values(
                "applicant_name",
                "date_of_birth",
                "gender",
                "contact_number",
                "email_id",
                "highest_qualification",
                "jobstatus",
                "highest_qualification",
                "college_institution",
                "work_experience",
                "teach_experience",
                "college_address",
                "residence_address",
                "domain_expert",
                "activities",
                "other_expert",
                "category"
               
            )[0]

            # print(request.user.email)
            # print("here")
            # print(submitted_info)

            data = {}

            for key, val in submitted_info.items():
                if key in ["domain_expert", "date_of_birth",'activities']:
                #     state_name = State.objects.filter(
                #         id=val).values("state_name")[0]
                #     data[key] = state_name['state_name']

                # elif key in ["city_choice_1", "city_choice_2", "city_choice_3"]:
                #     city_name = City.objects.filter(
                #         id=val).values('city_name')[0]
                #     # print(city_name)
                #     data[key] = city_name['city_name']
                    if key == "domain_expert":
                        data[key] = Subjects.objects.filter(id__in=eval(val)).values_list('subject',flat=True)
                        print(data[key])
                    
                    if key == "activities":
                        data[key] = User_Roles.objects.filter(role_id__in=eval(val)).values_list('role_name',flat=True)
                        print(data[key])
                        
                    if key == "date_of_birth":
                        data[key] = val.strftime("%b %d, %Y")

                else:
                    data[key] = val

               

            context = {
                "info": data,
                'is_doctore':is_doctor,
                # 'username': request.user.username
            }

            # print(data)

            return render(request, 'preapplied_preview.html', context)
        else:
            
            
           
            context = {'form': forms.ApplicationForm(
                initial={'email_id': request.user.email}),
                'is_doctore':is_doctor,
                }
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
            form_data.user = request.user
            form_data.save()

            # send mail about successful save
            username = request.user.username
            mail_subject = 'Teacher Registration Successful'
            to_email = request.user.email
            protocol = 'https' if request.is_secure() else 'http'

            send_registration_success_email(
                mail_subject, to_email, username, protocol)

            return redirect('addman')

        else:
            for field in form.errors:
                form[field].field.widget.attrs['class'] += ' is-invalid'
            # print(context)

            return render(request, 'application.html', {"form": form})

    else:
        return HttpResponse(request, htmlErrorCode)
        
@login_required(login_url="/login/")
def downloadman(request):
    # print("Downloading")
    try:
        application = Application.objects.all()
        print(application)
        return render(request, 'home/download_det.html',{'application':application})
    except Exception as e:
        print("Error in downlaod the excel sheet report",e)
        return('/')

@login_required(login_url="/login/")
def adminmenu(request):
    try:
        all_users = User.objects.filter(is_active=False)
        profiles = User.objects.all()
        subjects = Subjects.objects.all()
        reports = Application.objects.all().values().order_by('id')
        roles = User_Roles.objects.all()
        for rep in reports:
             rep['dom_exp'] = Subjects.objects.filter(id__in=eval(rep['domain_expert'])).values_list('subject',flat=True)
             rep['activity'] =  User_Roles.objects.filter(role_id__in=eval(rep['activities'])).values_list('role_name',flat=True)
                       
        context= {'all_users':all_users,'profiles':profiles ,'subjects':subjects,'reports':reports,'roles':roles}

        return render(request, 'home/usermanagement.html',context)
    except Exception as e:
        print("Error in downlaod the excel sheet report",e)
        return('/')

@login_required(login_url="/login/")
def ac_activate(request,id):
    try:
        acc = User.objects.get(id=id)
        acc.is_active = True
        acc.save()

        messages.success(request,"Account activated successfully")
        return redirect('adminmenu')
    except Exception as e:
        print("Error in downlaod the excel sheet report",e)
        return('/')
    
class SurveyResponse(LoginRequiredMixin,View):

    def get(self,request):
        try:
            data = SurveyDetails.objects.filter(createdby=request.user)
            return render(request,'surveyform.html',{'data':data})
        except Exception as e:
            print('Error',str(e))
            return('/')
    def post(self,request):
        try:
            subject = request.POST.get('subject')
            category = request.POST.get('category')
            book_name = request.POST.get('bookName')
            author = request.POST.get('authorName')
            publication = request.POST.get('publicationName')
            source_link = request.POST.get('bookLink')

            details = SurveyDetails()
            details.subject = subject
            details.category = category
            details.book_name = book_name
            details.author = author
            details.publication = publication
            details.source_link = source_link
            details.createdby = request.user
            details.save()
            return redirect('/survey')
        except Exception as e:
            print('Error',str(e))
            return redirect('/')
    

def delete_book(request, book_id):
    try:
        book = SurveyDetails.objects.get(id=book_id)
        book.delete()
        return JsonResponse({"message": "Book deleted successfully"}, status=200)
    except SurveyDetails.DoesNotExist:
        return JsonResponse({"message": "Book not found"}, status=404)

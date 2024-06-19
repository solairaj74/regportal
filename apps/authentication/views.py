from django.shortcuts import render, redirect
from .forms import LoginForm, SignUpForm
from django.contrib.auth import login, logout, authenticate, get_user_model
from django.contrib.auth.decorators import login_required
from django.template.loader import render_to_string
from django.contrib.sites.shortcuts import get_current_site
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.core.mail import EmailMessage
from django.contrib import messages
from django.contrib.auth.tokens import PasswordResetTokenGenerator
from django.contrib.auth.models import User
from django.db import transaction
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View
from apply.models import Application,Subjects,User_Roles
from django.db.models import Q


from django.core.mail import send_mail
from django.utils.html import strip_tags

from django.conf import settings

from captcha.models import CaptchaStore
from captcha.helpers import captcha_image_url
from django.http import JsonResponse

import six
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import datetime

emailUserName = 'projectmgmt@cdac.in'
emailPassword = 'Root123456#$'
subject = 'Email Verification'

class AccountActivationTokenGenerator(PasswordResetTokenGenerator):
    def _make_hash_value(self, user, timestamp):
        return (
            six.text_type(user.pk) + six.text_type(timestamp)  + six.text_type(user.is_active)
        )

account_activation_token = AccountActivationTokenGenerator()


def activate(request, uidb64, token):
    User = get_user_model()
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except:
        user = None

    # if user is not None and account_activation_token.check_token(user, token):
    if user is not None:
        
        check_expiry = (datetime.datetime.now() - user.date_joined).total_seconds() / 3600 # get hours
        print(check_expiry)    
        if user.is_active:
            messages.info(request, "An active account already exists for this email.")
        elif check_expiry <= 24:
            user.is_active = True
            print(user.date_joined)
            user.save()
            messages.success(request, "Thank you for your email confirmation. Now you can login.")
        else:
            user.delete()
            messages.info(request, "The link has expired, Register again")

        return redirect('login')
    else:
        messages.error(request, "Activation link is invalid!")

    return redirect('login')

def activateEmail(request, user, to_email):
    mail_subject = "Activate your user account."
    html_message = render_to_string("accounts/template_activate_account.html", {
        'user': user.username,
        'domain': get_current_site(request).domain,
        'uid': urlsafe_base64_encode(force_bytes(user.pk)),
        'token': account_activation_token.make_token(user),
        "protocol": 'https' if request.is_secure() else 'http'
    })
    
    plain_message = strip_tags(html_message)
    # "protocol": 'https' if request.is_secure() else 'http'
    #email = EmailMessage(mail_subject, message, to=[to_email])

    send_mail(
    mail_subject,
    plain_message,
    settings.EMAIL_HOST_USER,
    [to_email],
    fail_silently=False,
    html_message=html_message
    )
    # if email.send():
    #     messages.success(request, f'Dear <b>{user}</b>, please go to you email <b>{to_email}</b> inbox and click on \
    #             received activation link to confirm and complete the registration. <b>Note:</b> Check your spam folder.')
    # else:
    #     messages.error(request, f'Problem sending email to {to_email}, check if you typed it correctly.')


def cus_send_mail(request, user, to_email):
    try:
        server = smtplib.SMTP('smtp.cdac.in', 25)
        server.starttls()
        server.login(emailUserName, emailPassword)
     
        msg = MIMEMultipart()
        msg['From'] = emailUserName
        msg['To'] = to_email
        msg['Subject'] = subject
 
        # msg.attach(MIMEText(messsageContent, 'plain'))
        html = render_to_string("accounts/template_activate_account.html", {
            'user': user.username,
            'domain': get_current_site(request).domain,
            'uid': urlsafe_base64_encode(force_bytes(user.pk)),
            'token': account_activation_token.make_token(user),
            "protocol": 'https' if request.is_secure() else 'http'
        })
        msg.attach(MIMEText(html, 'html'))


        server.sendmail(emailUserName, to_email, msg.as_string())

        print(f'Email sent to {to_email}')
        # if server.send():
        #     messages.success(request, f'Dear <b>{user}</b>, please go to you email <b>{to_email}</b> inbox and click on \
        #             received activation link to confirm and complete the registration. <b>Note:</b> Check your spam folder.')
        # else:
        #     messages.error(request, f'Problem sending email to {to_email}, check if you typed it correctly.')

    except Exception as e:
        print(f"Error in sending email : {e}")


def login_view(request):
    form = LoginForm(request.POST or None)
   

    msg = None

    if request.method == "POST":

        if form.is_valid():
            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")
           
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                if request.user.is_staff:
                    return redirect('adminmenu')
                elif request.user.id == 5583:
                    return redirect('downloadman')
                else:
                    return redirect('addman')
            else:
                msg = 'Invalid credentials'
        else:
            msg = 'Wrong captcha'

    return render(request, "accounts/login.html", {"form": form, "msg": msg})


def register_user(request):
    msg = None
    success = False

    if request.method == "POST":
        form = SignUpForm(request.POST)

        if form.is_valid():
            # try:
            user = form.save(commit=False)
            user.is_active=False
            
            user.save()
            
            activateEmail(request, user, form.cleaned_data.get('email'))
            
            #cus_send_mail(request, user, form.cleaned_data.get('email'))

            username = form.cleaned_data.get("username")
            raw_password = form.cleaned_data.get("password1")
            user = authenticate(username=username, password=raw_password)
            
            msg = '<h5>Please check your email inbox for account activation email and then login.</h5><br><h5>If the mail does not appear in the Inbox, please check the spam folder</h5><br>'
            success = True    
            # except Exception as e:
            #     print("Exception occurred")
            #     print(e)
            #     success=False

            # return redirect("/login/")

        else:
            msg = ''
            print(form.errors)
    else:
        form = SignUpForm()

    return render(request, "accounts/register.html", {"form": form, "msg": msg, "success": success})


def send_registration_success_email(mail_subject, to_email, username, protocol):
    
    html_message = render_to_string('registration_success.html', {
        "username": username,
        "protocol": protocol
    })

    plain_message = strip_tags(html_message)

    send_mail(
        mail_subject, 
        plain_message, 
        settings.EMAIL_HOST_USER, 
        [to_email],
        fail_silently=False,
        html_message=html_message
    )
    
    
def returnCaptcha(request):
    to_json_response = dict()
    to_json_response['key'] = CaptchaStore.generate_key()
    to_json_response['image_url'] = captcha_image_url(to_json_response['key'])
    return JsonResponse(to_json_response)


class FilterTeachers(View):
    def post(self, request):
        try:
            if request.method == 'POST':
                domain_id = request.POST.get('domainID')
                exp = request.POST.get('teachExp')
                activity = request.POST.get('activity')
                category = request.POST.get('category')

                teachers = Application.objects.all()
                # print(domain_id,type(domain_id))
                if category is not None and category != "":
                    teachers = teachers.filter(category__contains=category)
                    
                if domain_id is not None and domain_id != "":
                    teachers = teachers.filter(domain_expert__contains=domain_id)

                if exp is not None and exp != "":
                    teachers = teachers.filter(work_experience__gte=exp)

                if activity is not None and activity != "":
                    teachers = teachers.filter(activities__contains=activity)


                # domain = [(qc.id, qc.subject) for qc in Subjects.objects.filter(id=domain_id)] if domain_id else [(qc.id, qc.subject) for qc in Subjects.objects.all()]
                domain = [(qc.id, qc.subject) for qc in Subjects.objects.all()]
                # action = [(qc.role_id, qc.role_name) for qc in User_Roles.objects.filter(role_id=activity)] if activity else [(qc.role_id, qc.role_name) for qc in User_Roles.objects.all()]
                action = [(qc.role_id, qc.role_name) for qc in User_Roles.objects.all()]


                all_teachers = [
                    {
                        'applicant_name': teacher.applicant_name,                            
                        'contact_number': str(teacher.contact_number),
                        'email_id': teacher.email_id,
                        'residence_address': teacher.residence_address,
                        'highest_qualification': teacher.highest_qualification,
                        'work_experience': teacher.work_experience,
                        'teach_experience': teacher.teach_experience,
                        'domain_expert': '<br>'.join(subject for number, subject in domain if str(number) in teacher.domain_expert), 
                        'activities': '<br>'.join(act for number, act in action if str(number) in teacher.activities), 
                        'other_expert': teacher.other_expert,
                        'category': teacher.category,
                    }
                    for teacher in teachers
                ]
               
                return JsonResponse(all_teachers, safe=False)

            else:
                return JsonResponse({'error': 'Invalid request'})
        except Exception as e:
            return JsonResponse({'error': f'Something went wrong: {e}'})



class PasswordReset(LoginRequiredMixin, View):
    login_url = '/login/'
    context = {}

    # def get(self,request):
    #     try:
    #         profiles = User.objects.all().values()
    #         return render(request, "accounts/resetPassword.html", {'profile':profiles})

    #     except Exception as e:
    #         print("Exception in password reset get",e)

    def post(self,request):
        try:
            with transaction.atomic():
                if request.user.is_superuser:
                    user_id = request.POST.get('userid')
                    password = request.POST.get('password1')

                    user_pwd = User.objects.get(id=user_id)
                    user_pwd.set_password(password)
                    user_pwd.save()
                    messages.success(request,"Password reset successfully")
                    # return redirect('adminmenu')
                    return JsonResponse({'success':1,'message':'Password reset successfully'})
                else:
                    messages.error(request,"Password reset failed")
                    return redirect('adminmenu')

        except Exception as e:
            print("Exception in Password Reset Post",str(e))
            return JsonResponse({'success':0,'message':"Unable to Reset Password"})

# Create your views here.
"""
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from .forms import LoginForm, SignUpForm

def login_view(request):
    form = LoginForm(request.POST or None)

    msg = None

    if request.method == "POST":

        if form.is_valid():
            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect("/")
            else:
                msg = 'Invalid credentials'
        else:
            msg = 'Error validating the form'

    return render(request, "accounts/login.html", {"form": form, "msg": msg})


def register_user(request):
    msg = None
    success = False

    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get("username")
            raw_password = form.cleaned_data.get("password1")
            user = authenticate(username=username, password=raw_password)

            msg = 'User created successfully.'
            success = True

            # return redirect("/login/")

        else:
            msg = 'Form is not valid'
    else:
        form = SignUpForm()

    return render(request, "accounts/register.html", {"form": form, "msg": msg, "success": success})
"""

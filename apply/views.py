import datetime

from django.http import HttpResponse
from django.shortcuts import render

from . import forms, models
import datetime
from django.contrib.auth.decorators import login_required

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
    if request.method == "GET":
        states_info = models.State.objects.all().values('state_name', 'short_code')

@login_required
def application_save_view(request):
    print(request.user.email)
    if request.method == "GET":
        context = {'form': forms.ApplicationForm(initial={'email_id': request.user.email})}

        return render(request, 'application.html', context)
    elif request.method == "POST":
        form = forms.ApplicationForm(request.POST)

        print(form.is_valid())

        if form.is_valid():
            print(form.is_valid())
            form_data = form.save()
            context = {'form': form_data}

            # return render(request, 'success.html', context)
            return render(request, 'application.html', context)

        else:
            for field in form.errors:
                form[field].field.widget.attrs['class'] += ' is-invalid'
            context = {'form': form}
            return render(request, 'application.html', context)
    else:
        return HttpResponse(request, htmlErrorCode)

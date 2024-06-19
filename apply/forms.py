import datetime
import re
from django import forms

from . import models

from .choices import gender_choices,category_choices

from datetime import date
from .models import Subjects,User_Roles


def calculate_age(born):
    today = date.today()
    return today.year - born.year - ((today.month, today.day) < (born.month, born.day))


def isValidName(string):
    regex = "^[A-Za-z][A-Za-z0-9_]{7,29}$";

    p = re.compile(regex)

    if (string == None):
        return False
    else:
        if (re.search(p, string)):
            return True
        else:
            return False


class ApplicationForm(forms.ModelForm):

    # def __init__(self, *args, **kwargs):
    #     super(ApplicationForm, self).__init__(*args, **kwargs)
    #     self.fields['city_choice_1'].choices = []
    #     self.fields['city_choice_2'].choices = []
    #     self.fields['city_choice_3'].choices = []
    #     self.fields['city_choice_1'].required = True
    #     self.fields['city_choice_2'].required = True
    #     self.fields['city_choice_3'].required = True

    def clean(self):
        super(ApplicationForm, self).clean()
        date_of_birth = self.cleaned_data.get("date_of_birth")
        work_experience = self.cleaned_data.get("work_experience")
        teach_experience = self.cleaned_data.get("teach_experience")
        # aadhaar_last = self.cleaned_data.get('aadhaar_last')

        applicant_name = self.cleaned_data.get('applicant_name')

        if isValidName(applicant_name):
            self._errors['applicant_name'] = self.error_class(
                [
                    "The applicant name is invalid."
                ]
            )

        # if (date_55_years_ago.date() <= date_of_birth)==False or (date_of_birth >= date_21_years_ago.date())==False:
        age = calculate_age(date_of_birth)
        if not 25 <= age <= 65:
            self._errors['date_of_birth'] = self.error_class(
                [
                    "The age should be between 25 years old and 65 years old"
                ]
            )

        if str(work_experience).isnumeric() == False :
            self._errors['work_experience'] = self.error_class(
                [
                    'Work Experience should only be numbers'
                ]
            )
        if str(teach_experience).isnumeric() == False :
            self._errors['teach_experience'] = self.error_class(
                [
                    'Teaching Experience should only be numbers'
                ]
            )
        if int(work_experience) < int(teach_experience) :
            self._errors['work_experience'] = self.error_class(
                [
                    'Total work experience should be greater'
                ]
            )
       
        selected_activities = self.cleaned_data.get('activities')
        if not selected_activities:
            self._errors['activities'] = self.error_class(
                [
                    'Please select at least one activity.'
                ]
            )
        return self.cleaned_data

    class Meta:
        model = models.Application
        fields = (
            "applicant_name",
            # "last_name",
            "date_of_birth",
            "gender",
            "jobstatus",
            "contact_number",
            "email_id",
            # 'ppo_number',
            # 'aadhaar_last',
            # 'known_languages',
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
            


            # # "subject",
            # "state_choice_1",
            # "city_choice_1",
            # "state_choice_2",
            # "city_choice_2",
            # "state_choice_3",
            # "city_choice_3",
            # 'signal_regiment',
            # 'comfortable_windows',
            # 'terminal_linux',
            # 'cbt_familiar',
            # 'network_config',
            # 'office_work',
            # 'travel_willing',
            # 'is_pwd',
            # 'has_laptop',
            # 'was_examiner',
        )
        widgets = {
            'date_of_birth': forms.widgets.DateInput(
                attrs={
                    'type': 'date',
                    'class': 'form-control',
                    'required': True
                },
            ),
            'applicant_name': forms.widgets.TextInput(
                attrs={
                    'class': 'form-control',
                    'required': True
                }
            ),
            # 'last_name': forms.widgets.TextInput(
            #     attrs={
            #         'class': 'form-control',
            #     }
            # ),
            'gender': forms.widgets.RadioSelect(
                attrs={
                    'class': 'form-radio-input',
                    'required': True
                },
                choices=gender_choices,
            ),
            'jobstatus': forms.widgets.RadioSelect(
                attrs={
                    'class': 'form-radio-input',
                    'required': True
                },
                choices= [('Working', 'Working'), ('Retired', 'Retired')],
            ),
            'contact_number': forms.widgets.TextInput(
                attrs={
                    'class': 'form-control',
                    'required': True
                }
            ),
            'email_id': forms.widgets.EmailInput(
                attrs={
                    'class': 'form-control',
                    'readonly': True
                }
            ),
            'college_institution': forms.widgets.TextInput(
                attrs={
                    'class': 'form-control',
                    'required': True
                }
            ),
            'work_experience': forms.widgets.NumberInput(
                attrs={
                    'class': 'form-control',
                    'required': True,
                }
            ),
            'teach_experience': forms.widgets.NumberInput(
                attrs={
                    'class': 'form-control',
                    'required': True,
                }
            ),
            'college_address': forms.widgets.TextInput(
                attrs={
                    'class': 'form-control',
                    'required': True
                }
            ),
            'residence_address': forms.widgets.TextInput(
                attrs={
                    'class': 'form-control',
                    'required': True
                }
            ),
            # 'aadhaar_last': forms.widgets.TextInput(
            #     attrs={
            #         'class': 'form-control',
            #         'legend': 'Aadhaar'
            #     },
            # ),
            # 'ppo_number': forms.widgets.TextInput(
            #     attrs={
            #         'class': 'form-control',
            #         'required': True
            #     }
            # ),
            'highest_qualification': forms.widgets.Select(
                attrs={
                    'class': 'form-select',
                    'required': True
                }
            ),
            'domain_expert': forms.SelectMultiple(
                choices=Subjects.objects.all().values_list('id','subject').distinct('subject'),attrs={
                    'class': 'form-control',
                    'required': True
                }
                #  choices=[],attrs={
                #     'class': 'form-control'
                # }
            ),
            'activities': forms.widgets.CheckboxSelectMultiple(
                attrs={
                    'class': 'form-check-input',
                },
                # choices=['1','2'],
                choices=User_Roles.objects.all().values_list('role_id','role_name').distinct('role_id'),

            ),

             'other_expert': forms.widgets.TextInput(
                attrs={
                    'class': 'form-control',
                     'required': False

                }
            ),
             'category': forms.widgets.RadioSelect(
                attrs={
                    'class': 'form-radio-input',
                    'required': True
                },
                choices=category_choices,
            ),
            # 'subject': forms.widgets.TextInput(
            #     attrs={
            #         'class': 'form-control',
            #     }
            # ),
            # 'known_languages': forms.widgets.TextInput(
            #     attrs={
            #         'class': 'form-control'
            #     }
            # ),
            # 'signal_regiment': forms.widgets.CheckboxInput(
            #     attrs={
            #         'class': 'form-check-input',
            #         'legend': 'Have you worked in a Signals/EME (ARMY)/Communications/Electrical(NAVY)/IT(IAF) ?'
            #     }
            # ),
            # 'comfortable_windows': forms.widgets.CheckboxInput(
            #     attrs={
            #         'class': 'form-check-input',
            #         'legend': 'Are you familiar with Windows operating systems ?'
            #     }
            # ),

            # 'cbt_familiar': forms.widgets.CheckboxInput(
            #     attrs={
            #         'class': 'form-check-input',
            #         'legend': 'Are you familiar with the computer based test(CBT) Exam conduction process ?'
            #     }
            # ),
            # 'terminal_linux': forms.widgets.CheckboxInput(
            #     attrs={
            #         'class': 'form-check-input',
            #         'legend': 'Are you comfortable using Terminal commands in Linux ?',
            #     }
            # ),

            # 'network_config': forms.widgets.CheckboxInput(
            #     attrs={
            #         'class': 'form-check-input',
            #         'legend': 'Have you configured network settings on the OS on your own ?'
            #     }
            # ),
            # 'office_work': forms.widgets.CheckboxInput(
            #     attrs={
            #         'class': 'form-check-input',
            #         'legend': 'Are you comfortable with office work on PC ?'
            #     }
            # ),

            # 'travel_willing': forms.widgets.CheckboxInput(
            #     attrs={
            #         'class': 'form-check-input',
            #         'legend': 'Are you willing to travel to other cities?'
            #     }
            # ),
            # 'is_pwd': forms.widgets.CheckboxInput(
            #     attrs={
            #         'class': 'form-check-input',
            #         'legend': 'Are you specialy challenged?'
            #     }
            # ),

            # 'has_laptop': forms.widgets.CheckboxInput(
            #     attrs={
            #         'class': 'form-check-input',
            #         'legend': 'Do you own a laptop/have access to one for online training of few hours?'
            #     }
            # ),
            # 'was_examiner': forms.widgets.CheckboxInput(
            #     attrs={
            #         'class': 'form-check-input',
            #         'legend': 'Have you attended or been invigilator/observer in online exams ?'
            #     }
            # ),

            # 'state_choice_1': forms.widgets.Select(
            #     attrs={
            #         'class': 'form-select',
            #         'required': True
            #     }
            # ),
            # 'city_choice_1': forms.widgets.Select(
            #     attrs={
            #         'class': 'form-select',
            #         'required': True
            #     }
            # ),
            # 'state_choice_2': forms.widgets.Select(
            #     attrs={
            #         'class': 'form-select',
            #         'required': True
            #     }
            # ),
            # 'city_choice_2': forms.widgets.Select(
            #     attrs={
            #         'class': 'form-select',
            #         'required': True
            #     }
            # ),
            # 'state_choice_3': forms.widgets.Select(
            #     attrs={
            #         'class': 'form-select',
            #         'required': True
            #     }
            # ),
            # 'city_choice_3': forms.widgets.Select(
            #     attrs={
            #         'class': 'form-select',
            #         'required': True
            #     }
            # ),
        }
    
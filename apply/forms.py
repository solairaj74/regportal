from django import forms

from . import models


class ApplicationForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super(ApplicationForm, self).__init__(*args, **kwargs)
        self.fields['city_choice_1'].choices = []
        self.fields['city_choice_2'].choices = []
        self.fields['city_choice_3'].choices = []

    class Meta:
        model = models.Application
        fields = (
            "applicant_name",
            "last_name",
            "date_of_birth",
            "gender",
            "contact_number",
            "email_id",
            'ppo_number',
            'aadhaar_last',
            # 'known_languages',
            "highest_qualification",
            # "subject",
            "state_choice_1",
            "city_choice_1",
            "state_choice_2",
            "city_choice_2",
            "state_choice_3",
            "city_choice_3",
            'signal_regiment',
            'installed_os',
            'network_config',
            'can_use_terminal',
            'basic_web_office',
            'managed_cbt',
            'travel_willing',
            'be_observer',
            'is_pwd',
            'willing_training',
        )
        help_texts= {
            'aadhaar_last': "Last 4 digits",
        }
        widgets = {
            'date_of_birth': forms.widgets.DateInput(
                attrs={
                    'type': 'date',
                    'class': 'form-control',
                },
            ),
            'applicant_name': forms.widgets.TextInput(
                attrs={
                    'class': 'form-control',
                }
            ),
            'last_name': forms.widgets.TextInput(
                attrs={
                    'class': 'form-control',
                }
            ),
            'gender': forms.widgets.Select(
                attrs={
                    'class': 'form-select',
                },
            ),
            'contact_number': forms.widgets.TextInput(
                attrs={
                    'class': 'form-control',
                }
            ),
            'email_id': forms.widgets.EmailInput(
                attrs={
                    'class': 'form-control',
                    'readonly': True
                }
            ),
            'aadhaar_last': forms.widgets.TextInput(
                attrs={
                    'class': 'form-control',
                    'legend': 'Aadhaar'
                },
            ),
            'ppo_number': forms.widgets.TextInput(
                attrs={
                    'class': 'form-control',
                }
            ),
            'highest_qualification': forms.widgets.Select(
                attrs={
                    'class': 'form-select'
                }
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
            'signal_regiment': forms.widgets.CheckboxInput(
                attrs={
                    'class': 'form-check-input',
                    'legend': 'Have you worked in a signal regiment?'
                }
            ),
            'installed_os': forms.widgets.CheckboxInput(
                attrs={
                    'class': 'form-check-input',
                    'legend': 'Have you installed Windows / Linux operating system yourself?'
                }
            ),
            'network_config': forms.widgets.CheckboxInput(
                attrs={
                    'class': 'form-check-input',
                    'legend': 'Have you configured network settings on the OS on your own?'
                }
            ),
            'can_use_terminal': forms.widgets.CheckboxInput(
                attrs={
                    'class': 'form-check-input',
                    'legend': 'Are you comfortable using Terminal based commands in both Windows and Linux?'
                }
            ),
            'basic_web_office': forms.widgets.CheckboxInput(
                attrs={
                    'class': 'form-check-input',
                    'legend': 'Have you used basic functionalities of  web browsers and office applications?'
                }
            ),
            'managed_cbt': forms.widgets.CheckboxInput(
                attrs={
                    'class': 'form-check-input',
                    'legend': 'Have you ever managed any computer based Test before?'
                }
            ),
            'travel_willing': forms.widgets.CheckboxInput(
                attrs={
                    'class': 'form-check-input',
                    'legend': 'Are you willing to travel to other cities?'
                }
            ),
            'be_observer': forms.widgets.CheckboxInput(
                attrs={
                    'class': 'form-check-input',
                    'legend': 'Are you willing to play the role of Exam observer?'
                }
            ),
            'is_pwd': forms.widgets.CheckboxInput(
                attrs={
                    'class': 'form-check-input',
                    'legend': "Are you specially challenged?"
                }
            ),
            'willing_training': forms.widgets.CheckboxInput(
                attrs={
                    'class': 'form-check-input',
                    'legend': "Are you comfortable for a day training programme through video conference?"
                }
            ),

            'state_choice_1': forms.widgets.Select(
                attrs={
                    'class': 'form-select'
                }
            ),
            'city_choice_1': forms.widgets.Select(
                attrs={
                    'class': 'form-select'
                }
            ),
            'state_choice_2': forms.widgets.Select(
                attrs={
                    'class': 'form-select'
                }
            ),
            'city_choice_2': forms.widgets.Select(
                attrs={
                    'class': 'form-select'
                }
            ),
            'state_choice_3': forms.widgets.Select(
                attrs={
                    'class': 'form-select'
                }
            ),
            'city_choice_3': forms.widgets.Select(
                attrs={
                    'class': 'form-select'
                }
            ),
        }

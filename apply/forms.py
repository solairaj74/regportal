from django import forms

from . import models


class ApplicationForm(forms.ModelForm):
    
    def __init__(self, *args, **kwargs):
        super(ApplicationForm, self).__init__(*args, **kwargs)
        # self.fields['city_choice_1'].choices = []
        # self.fields['city_choice_2'].choices = []
        # self.fields['city_choice_3'].choices = []
    class Meta:
        model = models.Application
        fields = (
            "applicant_name",
            "date_of_birth",
            "gender",
            "contact_number",
            "email_id",
            'ppo_number',
            'is_IT_Literate',
            "highest_qualification",
            "subject",
            "state_choice_1",
            "city_choice_1",
            "state_choice_2",
            "city_choice_2",
            "state_choice_3",
            "city_choice_3",
        )
        widgets = {
            'date_of_birth': forms.widgets.DateInput(
                attrs={
                    'type': 'date',
                    'class': 'form-control',
                }
            ),
            'applicant_name': forms.widgets.TextInput(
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
            'ppo_number': forms.widgets.TextInput(
                attrs={
                    'class': 'form-control',
                }
            ),
            'is_IT_Literate': forms.widgets.CheckboxInput(
                attrs={
                    'class': 'slider form-check-input',
                },
            ),
            'highest_qualification': forms.widgets.Select(
                attrs={
                    'class': 'form-select'
                }
            ),
            'subject': forms.widgets.TextInput(
                attrs={
                    'class': 'form-control',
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

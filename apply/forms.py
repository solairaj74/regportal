from django import forms
# from phonenumber_field.wid import PhoneNumberField

from . import models


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = models.Application
        fields = (
            "applicant_name",
            "date_of_birth",
            "gender",
            "contact_number",
            "email_id",
            "permanent_address",
            "communication_address",
            "state_choice_1",
            "city_choice_1",
            "state_choice_2",
            "city_choice_2",
            "state_choice_3",
            "city_choice_3",
        )
        widgets = {
            'applicant_name': forms.widgets.TextInput(
                attrs={
                    'class': 'form-control',
                }
            ),
            'date_of_birth': forms.widgets.DateInput(
                attrs={
                    'type': 'date',
                    'class': 'form-control',
                }
            ),
            "gender": forms.widgets.Select(
                attrs={
                    'class': 'form-control'
                },
            ),
            "contact_number": forms.TextInput(
                attrs={
                    'class': 'form-control'
                }
            ),
            "email_id": forms.widgets.EmailInput(
                attrs={
                    'class': 'form-control'
                },
            ),
            "permanent_address": forms.widgets.Textarea(
                attrs={
                    'class': 'form-control'
                },
            ),
            "communication_address": forms.widgets.Textarea(
                attrs={
                    'class': 'form-control'
                },
            ),
            "state_choice_1": forms.widgets.Select(
                attrs={
                    'class': 'form-select'
                },
            ),
            "city_choice_1": forms.widgets.Select(
                attrs={
                    'class': 'form-select'
                },
            ),
            "state_choice_2": forms.widgets.Select(
                attrs={
                    'class': 'form-select'
                },
            ),
            "city_choice_2": forms.widgets.Select(
                attrs={
                    'class': 'form-select'
                },
            ),
            "state_choice_3": forms.widgets.Select(
                attrs={'class': 'form-select'
                },
            ),
            "city_choice_3": forms.widgets.Select(
                attrs={
                    'class': 'form-select'
                },
            ),
        }

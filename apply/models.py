from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

from django.core.validators import MinValueValidator, MaxValueValidator


from .choices import gender_choices, qualification_choices, language_choices



# Create your models here.

class State(models.Model):
    state_name = models.CharField(
        verbose_name="State Name", unique=True, null=False, blank=False, max_length=100)
    short_code = models.CharField(
        verbose_name="State Code", unique=True, null=False, blank=False, max_length=10)

    created_on = models.DateTimeField(
        null=False, blank=False, editable=False, verbose_name="Created On", auto_now_add=True)

    updated_on = models.DateTimeField(
        null=False, blank=False, editable=True, verbose_name="Updated On", auto_now_add=True)

    def __str__(self):
        return str(self.state_name)


class City(models.Model):
    city_name = models.CharField(
        verbose_name="City Name", unique=True, null=False, blank=False, max_length=120)
    short_code = models.CharField(
        verbose_name="City Code", unique=True, null=False, blank=False, max_length=10)

    state_id = models.ForeignKey(State, on_delete=models.CASCADE)

    created_on = models.DateTimeField(
        null=False, blank=False, editable=False, verbose_name="Created On", auto_now_add=True)

    updated_on = models.DateTimeField(
        null=False, blank=False, editable=True, verbose_name="Updated On", auto_now_add=True)

    def __str__(self):
        return str(self.city_name)

    class Meta:
        verbose_name_plural = "Cities"


class Application(models.Model):
    applicant_name = models.CharField(
        verbose_name="First Name", 
        unique=True, null=False, blank=False, max_length=100, 
        help_text="First Name"
        )
    last_name = models.CharField(
        verbose_name="Last Name", 
        unique=True, null=False, blank=False, max_length=20, 
        help_text="Last Name"
        )

    date_of_birth = models.DateField(
        verbose_name="DoB", unique=False, null=False, blank=False)

    gender = models.CharField(choices=gender_choices,
                              max_length=25, null=True, blank=True)

    contact_number = PhoneNumberField(
        unique=True, null=False, blank=False, region='IN')
    email_id = models.EmailField(
        verbose_name="Email", help_text="Registered Email ID")

    ppo_number = models.CharField(
        unique=True, blank=False, null=False, max_length=15, 
        verbose_name="Personnel ID",
        help_text="Personnel ID"
        )

    aadhaar_last = models.CharField(
        max_length=5, unique=False, null=False, blank=False, help_text="last 4 digits of Aadhaar"
    )

    # permanent_address = models.TextField(verbose_name="Permanent Address", blank=False, 
    # unique=False, null=False)
    # communication_address = models.TextField(verbose_name="Communication Address", 
    # blank=False, unique=False, null=False)

    highest_qualification = models.CharField(
        max_length=15, choices=qualification_choices, verbose_name="Qualification", unique=False, null=False,
        blank=True)

    # subject = models.CharField(
    #     max_length=30, null=True, blank=True, unique=False, help_text="Optional")

    # known_languages = models.CharField(
    #     max_length=120, unique=False, null=False, blank=False, help_text="Separate by comma.")

    state_choice_1 = models.ForeignKey(
        State, on_delete=models.CASCADE, related_name="State_1")
    city_choice_1 = models.ForeignKey(
        City, on_delete=models.CASCADE, related_name="City_1")

    state_choice_2 = models.ForeignKey(
        State, on_delete=models.CASCADE, related_name="State_2")
    city_choice_2 = models.ForeignKey(
        City, on_delete=models.CASCADE, related_name="City_2")

    state_choice_3 = models.ForeignKey(
        State, on_delete=models.CASCADE, related_name="State_3")
    city_choice_3 = models.ForeignKey(
        City, on_delete=models.CASCADE, related_name="City_3")

    installed_os = models.BooleanField(
        default=False,
        verbose_name="Have you installed Windows / Linux operating system yourself?"
    )
    network_config = models.BooleanField(
        default=False,
        verbose_name="Have you configured network settings on the OS on your own?"
    )

    can_use_terminal = models.BooleanField(
        default=False,
        verbose_name="Are you comfortable using Terminal based commands in both Windows and Linux?"
    )
    basic_web_office = models.BooleanField(
        default=False,
        verbose_name="Have you used basic functionalities of  web browsers and office applications?"
    )

    managed_cbt = models.BooleanField(
        default=False,
        verbose_name="Have you ever managed any computer based Test before?"
    )
    travel_willing = models.BooleanField(
        default=False,
        verbose_name="Are you willing to travel to other cities?"
    )

    signal_regiment = models.BooleanField(
        default=False, null=False,
        verbose_name="Have you worked in a signal regiment?",
        help_text="Have you worked in a signal regiment?"
    )

    be_observer = models.BooleanField(
        default=False, null=False,
        verbose_name="Are you willing to play the role of Exam observer?",
        help_text="Are you willing to play the role of Exam observer?"
    )

    is_pwd = models.BooleanField(
        default=False, null=False, 
        verbose_name="Are you specially challenged?", 
        help_text="Are you specially challenged?"
    )
    willing_training = models.BooleanField(
        default=False, null=False, 
        verbose_name="Are you comfortable for a day training programme through video conference?", 
        help_text="Are you comfortable for a day training programme through video conference?"
    )

    created_on = models.DateTimeField(
        null=False, blank=False, editable=False, verbose_name="Created On", auto_now_add=True)

    updated_on = models.DateTimeField(
        null=False, blank=False, editable=True, verbose_name="Updated On", auto_now_add=True)

    def __str__(self):
        return str(self.applicant_name) + " " + str(self.last_name) + "_" + str(self.email_id)

from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

from django.core.validators import MinValueValidator, MaxValueValidator


from .choices import qualification_choices, language_choices
from django.contrib.auth.models import User


# Create your models here.

# class State(models.Model):
#     state_name = models.CharField(
#         verbose_name="State Name", unique=True, null=False, blank=False, max_length=100)
#     short_code = models.CharField(
#         verbose_name="State Code", unique=True, null=False, blank=False, max_length=10)

#     created_on = models.DateTimeField(
#         null=False, blank=False, editable=False, verbose_name="Created On", auto_now_add=True)

#     updated_on = models.DateTimeField(
#         null=False, blank=False, editable=True, verbose_name="Updated On", auto_now_add=True)

#     def __str__(self):
#         return str(self.state_name)


# class City(models.Model):
#     city_name = models.CharField(
#         verbose_name="City Name", unique=True, null=False, blank=False, max_length=120)
#     short_code = models.CharField(
#         verbose_name="City Code", unique=True, null=False, blank=False, max_length=10)

#     state_id = models.ForeignKey(State, on_delete=models.CASCADE)

#     created_on = models.DateTimeField(
#         null=False, blank=False, editable=False, verbose_name="Created On", auto_now_add=True)

#     updated_on = models.DateTimeField(
#         null=False, blank=False, editable=True, verbose_name="Updated On", auto_now_add=True)

#     def __str__(self):
#         return str(self.city_name)

#     class Meta:
#         verbose_name_plural = "Cities"

class Subjects(models.Model):
    id = models.BigAutoField(primary_key=True)
    subject = models.CharField(max_length=100, blank=True, null=True)
    created_date = models.DateTimeField(blank=True, null=True,auto_now_add=True)
    updated_date = models.DateTimeField(auto_now_add=True)
    isactive = models.BooleanField(default=1)

    def __str__(self):
        return self.subject

class Application(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    applicant_name = models.CharField(
        verbose_name="Name",
        null=False, blank=False, max_length=150,
        help_text="Name"
    )
    # last_name = models.CharField(
    #     verbose_name="Last Name",
    #     unique=True, null=False, blank=False, max_length=20,
    #     help_text="Last Name"
    #     )

    date_of_birth = models.DateField(
        verbose_name="DoB", unique=False, null=False, blank=False)

    gender = models.CharField(max_length=25, null=True, blank=True)
    jobstatus = models.CharField(max_length=25, null=True, blank=True)

    contact_number = PhoneNumberField(
        unique=True, null=False, blank=False, region='IN')
    email_id = models.EmailField(
        verbose_name="Email", help_text="Registered Email ID", unique=True)


    # ppo_number = models.CharField(
    #     unique=True, blank=False, null=False, max_length=15,
    #     verbose_name="Personnel ID",
    #     help_text="Personnel ID"
    # )

    # aadhaar_last = models.CharField(
    #     max_length=4, unique=False, null=False, blank=False, help_text="last 4 digits of Aadhaar"
    # )

    # permanent_address = models.TextField(verbose_name="Permanent Address", blank=False,
    # unique=False, null=False)
    # communication_address = models.TextField(verbose_name="Communication Address",
    # blank=False, unique=False, null=False)

    highest_qualification = models.CharField(
        max_length=15, choices=qualification_choices, verbose_name="Qualification", unique=False, null=False,
        blank=True)
    college_institution = models.CharField(
        verbose_name="college_name",
        null=False, blank=False, max_length=150,
        help_text="college_name"
    )
    work_experience = models.IntegerField(null=False, blank=False)
    teach_experience = models.IntegerField(null=False, blank=False)
    college_address = models.CharField(
        verbose_name="college_address",
        null=False, blank=False, max_length=350,
        help_text="college_address"
    )
    residence_address = models.CharField(
        verbose_name="residence_address",
        null=False, blank=False, max_length=350,
        help_text="residence_address"
    )
    domain_expert = models.CharField(
        verbose_name="domain_expert",
        null=False, blank=False, max_length=500,
        help_text="domain_expert"
    )
    activities = models.CharField(
        verbose_name="Activities", max_length=150,
        blank=False, null=False, unique=False,
    )
    other_expert = models.CharField(
        verbose_name="domain_expert",
        null=True, blank=True, max_length=500,
        help_text="domain_expert"
    )
    category = models.CharField(max_length=250,  blank=True)
    # subject = models.CharField(
    #     max_length=30, null=True, blank=True, unique=False, help_text="Optional")

    # known_languages = models.CharField(
    #     max_length=120, unique=False, null=False, blank=False, help_text="Separate by comma.")

    # state_choice_1 = models.ForeignKey(
    #     State, on_delete=models.CASCADE, related_name="State_1")
    # city_choice_1 = models.ForeignKey(
    #     City, on_delete=models.CASCADE, related_name="City_1")

    # state_choice_2 = models.ForeignKey(
    #     State, on_delete=models.CASCADE, related_name="State_2")
    # city_choice_2 = models.ForeignKey(
    #     City, on_delete=models.CASCADE, related_name="City_2")

    # state_choice_3 = models.ForeignKey(
    #     State, on_delete=models.CASCADE, related_name="State_3")
    # city_choice_3 = models.ForeignKey(
    #     City, on_delete=models.CASCADE, related_name="City_3")

    # signal_regiment = models.BooleanField(
    #     default=False, null=False,
    #     verbose_name="Have you worked in a Signals/EME (ARMY)/Communications/Electrical(NAVY)/IT(IAF) ?",
    #     help_text="Have you worked in a Signals/EME (ARMY)/Communications/Electrical(NAVY)/IT(IAF) ?"
    # )
    # comfortable_windows = models.BooleanField(
    #     default=False,
    #     verbose_name="Are you familiar with Windows operating systems ?",
    #     help_text="Are you familiar with Windows operating systems ?"
    # )

    # terminal_linux = models.BooleanField(
    #     default=False,
    #     verbose_name="Are you comfortable using Terminal commands in Linux ?",
    #     help_text="Are you comfortable using Terminal commands in Linux ?"
    # )
    # cbt_familiar = models.BooleanField(
    #     default=False,
    #     verbose_name="Are you familiar with the computer based test(CBT) Exam conduction process ?",
    #     help_text="Are you familiar with the computer based test(CBT) Exam conduction process ?"
    # )

    # network_config = models.BooleanField(
    #     default=False,
    #     verbose_name="Have you configured network settings on the OS on your own ?",
    #     help_text="Have you configured network settings on the OS on your own ?"
    # )

    # office_work = models.BooleanField(
    #     default=False,
    #     verbose_name="Are you comfortable with office work on PC ?",
    #     help_text="Are you comfortable with office work on PC ?"
    # )

    # travel_willing = models.BooleanField(
    #     default=False,
    #     verbose_name="Are you willing to travel to other cities?",
    #     help_text="Are you willing to travel to other cities?"
    # )

    # is_pwd = models.BooleanField(
    #     default=False,
    #     verbose_name="Are you specialy challenged?",
    #     help_text="Are you specialy challenged?"
    # )

    # has_laptop = models.BooleanField(
    #     default=False,
    #     verbose_name="Do you own a laptop/have access to one for online training of few hours?",
    #     help_text="Do you own a laptop/have access to one for online training of few hours?"
    # )

    # was_examiner = models.BooleanField(
    #     default=False,
    #     verbose_name="Have you attended or been invigilator/observer in online exams ?",
    #     help_text="Have you attended or been invigilator/observer in online exams ?"
    # )

    created_on = models.DateTimeField(
        null=False, blank=False, editable=False, verbose_name="Created On", auto_now_add=True)

    updated_on = models.DateTimeField(
        null=False, blank=False, editable=True, verbose_name="Updated On", auto_now_add=True)

    def __str__(self):
        return str(self.applicant_name) +  "_" + str(self.email_id)


class User_Roles(models.Model):
    role_id=models.AutoField(primary_key=True)
    role_name = models.CharField(max_length=100, blank=True)
    role_desc = models.CharField(max_length=100, blank=True)
    created_by = models.IntegerField(default=1)
    updated_by = models.IntegerField(default=1)
    created_date = models.DateTimeField(blank=True, null=True, auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True,blank=True, null=True,)
    isactive = models.SmallIntegerField(blank=True, null=True, default = 1)

class SurveyDetails(models.Model):
    id = models.AutoField(primary_key=True)
    subject = models.CharField(max_length=1000)
    category = models.CharField(max_length=1000)
    book_name = models.TextField(max_length=1000)
    author = models.CharField(max_length=1000)
    publication = models.CharField(max_length=1000,null=True)
    source_link = models.URLField(max_length=2500)
    createdby = models.ForeignKey(User,on_delete=models.PROTECT)
    is_deleted = models.BooleanField(default=False)
    created_date = models.DateTimeField(blank=True, null=True, auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True,blank=True, null=True)

class Doctors_list(models.Model):
    id = models.AutoField(primary_key=True)
    email_id = models.EmailField()
    phone_number = models.CharField(max_length=20,null=True,blank=True)
    isactive = models.SmallIntegerField(default=1,null=True, blank=True)
    created_date = models.DateTimeField(blank=True, null=True, auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True,blank=True, null=True)
    createdby = models.ForeignKey(User,on_delete=models.PROTECT)
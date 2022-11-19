from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

# import uuid

gender_choices = [("Male","Male"),("Female","Female"),("Others","Others")]
# Create your models here.

class State(models.Model):
    state_name = models.CharField(verbose_name="State Name", unique=True, null=False, blank=False, max_length=100)
    short_code = models.CharField(verbose_name="State Code", unique=True, null=False, blank=False, max_length=10)
    
    created_on = models.DateTimeField(
        null=False, blank=False, editable=False, verbose_name="Created On", auto_now_add=True)

    updated_on = models.DateTimeField(
        null=False, blank=False, editable=True, verbose_name="Updated On", auto_now_add=True)

    def __str__(self):
        return str(self.state_name)

class City(models.Model):
    city_name = models.CharField(verbose_name="City Name", unique=True, null=False, blank=False, max_length=120)
    short_code = models.CharField(verbose_name="City Code", unique=True, null=False, blank=False, max_length=10)
    
    state_id = models.ForeignKey(State, on_delete=models.CASCADE)

    created_on = models.DateTimeField(
        null=False, blank=False, editable=False, verbose_name="Created On", auto_now_add=True)

    updated_on = models.DateTimeField(
        null=False, blank=False, editable=True, verbose_name="Updated On", auto_now_add=True)

    def __str__(self):
        return str(self.city_name)

    class Meta:
        verbose_name_plural="Cities"

class Application(models.Model):
    applicant_name = models.CharField(verbose_name="Applicant", unique=True, null=False, blank=False, max_length=100)

    date_of_birth = models.DateField(
        verbose_name="DoB", unique=False, null=False, blank=False)

    gender = models.CharField(choices=gender_choices, max_length=25, null=True, blank=True)
    
    contact_number = PhoneNumberField(unique=True, null=False, blank=False, region='IN')
    email_id = models.EmailField(verbose_name="Email")
    
    permanent_address = models.TextField(verbose_name="Permanent Address", blank=False, unique=False, null=False)
    communication_address = models.TextField(verbose_name="Communication Address", blank=False, unique=False, null=False)

    state_choice_1 = models.ForeignKey(State, on_delete=models.CASCADE, related_name="State_1")
    city_choice_1 = models.ForeignKey(City, on_delete=models.CASCADE, related_name="City_1")

    state_choice_2 = models.ForeignKey(State, on_delete=models.CASCADE, related_name="State_2")
    city_choice_2 = models.ForeignKey(City, on_delete=models.CASCADE, related_name="City_2")

    state_choice_3 = models.ForeignKey(State, on_delete=models.CASCADE, related_name="State_3")
    city_choice_3 = models.ForeignKey(City, on_delete=models.CASCADE, related_name="City_3")

    created_on = models.DateTimeField(
        null=False, blank=False, editable=False, verbose_name="Created On", auto_now_add=True)

    updated_on = models.DateTimeField(
        null=False, blank=False, editable=True, verbose_name="Updated On", auto_now_add=True)

    def __str__(self):
        return str(self.applicant_name) + "_" + str(self.email_id)
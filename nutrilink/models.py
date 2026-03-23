from django.db import models
from django.contrib.auth.models import AbstractUser, Group, Permission

# Create your models here.
class User(AbstractUser):
    groups = models.ManyToManyField(
    Group,
    relatad_name  = 'food_user_groups',
    blank = True,
    help_text = 'the group this user belong to',
    verbose_name= 'groups')

    user_permissions = models.ManyToManyField(
    Permission,
    relatad_name  = 'food_user_permissions',
    blank = True,
    help_text = 'specific permissions to this user',
    verbose_name= 'user_permissions')


    ROLE_CHOICES = [
        ('donor', 'Donor'),
        ('ngo', 'NGO'),
        ('volunteer', 'Volunteer')
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    organisation_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15) 
    location = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    Registration_number = models.CharField(max_length=50, blank=True, null=True)
    donate_to = models.CharField(max_length=100)

class Food(models.Model):
    FOOD_LIST = [
        ('fruits', 'Fruits'),
        ('vegetables', 'Vegetables'),
        ('grains', 'Grains'),
        ('dairy', 'Dairy'),
        ('meat', 'Meat'),
        ('beverages', 'Beverages'),
        ('cooked_food', 'Cooked Food'),
        ('other', 'Other')          

    ]
    donor = models.ForeignKey(User, on_delete=models.CASCADE)
    
    quantity = models.IntegerField()
    food_type = models.CharField(max_length=20, choices=FOOD_LIST)
    description = models.TextField(blank=True, null=True)
    pickup_location = models.CharField(max_length=255)
    pickup_time = models.DateTimeField()
    contact_infood = models.CharField()
    claimed_by = models.ForeignKey()
    status = models.CharField(max_length=20, default='available')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)           


    def __str__(self):
        return '__all__'

class Donation(models.Model):   #let this coorepond with recreg.html and donation form         

    FOOD_LIST = [
        ('fruits', 'Fruits'),
        ('vegetables', 'Vegetables'),
        ('grains', 'Grains'),
        ('dairy', 'Dairy'),
        ('meat', 'Meat'),
        ('beverages', 'Beverages'),
        ('cooked_food', 'Cooked Food'),
        ('other', 'Other')
    ]
    donor_name = models.CharField(max_length=200)  
    first_name = models.CharField(max_length=200)
    last_name = models.CharField(max_length=200)
    food_received = models.CharField(max_length=20, choices=FOOD_LIST)
    org_email = models.CharField(max_length=200)
    org_NO = models.CharField(max_length=200)
    DoB = models.DateTimeField(max_length=200)


class NGO(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    location = models.CharField(max_length=200)
    latitude = models.FloatField()
    longitude = models.FloatField()
    phone = models.CharField(max_length=15)

    def __str__(self):
        return self.name    
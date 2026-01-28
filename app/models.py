from django.db import models
from django.contrib.auth.models import User
from django import forms

# Create your models here.

# to create database and tables using python classes without using SQL code on django administration page
# to store the information of NGOs that register

# DONOR MODELS
class Donor(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE,related_name="donor")
    full_name=models.CharField(max_length=225)
    contact_number=models.CharField(max_length=15)
    email=models.EmailField()
    city=models.CharField(max_length=100)

    def __str__(self):
        return self.full_name
    

# volunteer models
class Volunteer(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE,related_name="volunteer")
    full_name=models.CharField(max_length=225)
    city=models.CharField(max_length=225)
    contact_number=models.CharField(max_length=225)
    email=models.EmailField()

    def __str__(self):
        return self.full_name
    
class VolunteerStatus(models.Model):
    volunteer_name=models.CharField(max_length=100)
    item=models.CharField(max_length=100)
    status=models.CharField(max_length=50)
    eta=models.CharField(max_length=50)

    def __str__(self):
        return f"{self.volunteer_name} - {self.item} ({self.status})"

# NGO MODELS 
class NGO(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE,related_name="ngo")
    ngo_name=models.CharField(max_length=225)
    city=models.CharField(max_length=225)
    contact_number=models.CharField(max_length=225)
    email=models.EmailField()

    def __str__(self):
        return self.ngo_name

    
class DonationRequest(models.Model):
    STATUS_CHOICE=[
        ('Pending','Pending'),
        ('Accepted','Accepted'),
        ('Rejected','Rejected'),
        ('Claimed','Claimed'),
        ('Delivered','Delivered'),
        ]
    donor_name=models.ForeignKey(Donor,on_delete=models.CASCADE) #make it connected to donor class as one to many relationship -> one user many donation requests
    item_name=models.CharField(max_length=100)
    quantity=models.IntegerField()
    expiry_date=models.DateField()
    location=models.CharField(max_length=100)
    status=models.CharField(max_length=20,choices=STATUS_CHOICE)
    volunteer=models.ForeignKey(Volunteer,on_delete=models.SET_NULL,null=True,blank=True)
    def __str__(self):
        return f"{self.donor_name} - {self.item_name} {(self.status)}"





    





from django.contrib import admin
from .models import NGO,DonationRequest,VolunteerStatus
# Register your models here.

admin.site.register(NGO)
admin.site.register(DonationRequest)
admin.site.register(VolunteerStatus)

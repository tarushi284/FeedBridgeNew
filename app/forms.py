from django import forms
from .models import NGO,Donor,DonationRequest,Volunteer


# NGO FORMS
class NGORegistration(forms.ModelForm):
    class Meta:
        model=NGO
        fields=['ngo_name','city','contact_number','email']

class NGOUpdateForm(forms.ModelForm):
    class Meta:
        model=NGO
        fields=['ngo_name','email','city','contact_number']

    def __init__(self, *args, **kwargs):
        super(NGOUpdateForm, self).__init__(*args, **kwargs)

        # Define placeholders for each field
        placeholders = {
            'ngo_name': 'Enter your NGO name',
            'email': 'Enter your email',
            'city': 'Enter your city',
            'contact_number': 'Enter contact number'
        }

        for field_name, field in self.fields.items():
            field.widget.attrs.update({
                'class': 'w-full p-3 border rounded',
                'placeholder': placeholders.get(field_name, '')
            })

# DONOR FORMS
class DonorRegistration(forms.ModelForm):
    class Meta:
        model=Donor
        fields=['full_name','city','contact_number','email']


class DonationRequestForm(forms.ModelForm):
    class Meta:
        model=DonationRequest
        fields=['item_name','quantity','expiry_date','location']

# volunteer forms
class VolunteerRegistration(forms.ModelForm):
    class Meta:
        model=Volunteer
        fields=['full_name','city','contact_number','email']


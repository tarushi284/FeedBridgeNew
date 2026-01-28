from django.shortcuts import render,redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from .forms import NGORegistration,NGOUpdateForm,DonorRegistration,DonationRequestForm,VolunteerRegistration
from .models import NGO,DonationRequest,VolunteerStatus,Donor,Volunteer
from django.contrib import messages
# Create your views here.

# form signup page
def authView(request):
    if request.method=="POST":
        form=UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form=UserCreationForm()
    return render(request,"registration/register.html",{"form":form})


@login_required
def homepage(request):
    return render(request,"registration/index.html")



# NGO views
@login_required
def ngodash(request):
    # ✅ Step 1: Check if user is a registered NGO
    try:
        ngo = NGO.objects.get(user=request.user)
    except NGO.DoesNotExist:
        return redirect('ngo_register_view')

    # ✅ Step 2: Get pending donation requests
    donation_requests = DonationRequest.objects.filter(status="Pending")

    # ✅ Step 3: Get all volunteers
    all_volunteers = Volunteer.objects.all()

    # ✅ Step 4: For each volunteer, check their delivery status if any
    volunteer_info = []
    for v in all_volunteers:
        # Get their latest delivery or claim status if available
        last_claim = DonationRequest.objects.filter(volunteer=v).order_by('-id').first()
        if last_claim:
            status = last_claim.status
            item = last_claim.item_name
            location = last_claim.location
        else:
            status = "Available"
            item = "-"
            location = "-"
        
        volunteer_info.append({
            'name': v.full_name,
            'email': v.email,
            'contact': v.contact_number,
            'city': v.city,
            'status': status,
            'item': item,
            'location': location
        })

    # ✅ Step 5: Render all this
    if request.method == "POST":
        form = NGOUpdateForm(request.POST, instance=ngo)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully!")
            return redirect('ngodash')
    else:
        form = NGOUpdateForm()

    return render(request, 'registration/ngo_dash.html', {
        'donation_requests': donation_requests,
        'volunteer_info': volunteer_info,
        'form': form
    })




@login_required
def ngo_register_view(request):
    # 🛑 Block users who already have an NGO
    if NGO.objects.filter(user=request.user).exists():
        messages.warning(request, "You are already registered as an NGO.")
        return redirect('ngodash')

    if request.method == "POST":
        form = NGORegistration(request.POST)
        if form.is_valid():
            ngo = form.save(commit=False)
            ngo.user = request.user
            ngo.save()
            messages.success(request, "NGO profile created successfully!")
            return redirect('ngodash')
        else:
            # 👇 Show the validation errors in template
            messages.error(request, "Form is invalid. Please check the fields.")
    else:
        form = NGORegistration()

    return render(request, 'registration/ngo_register.html', {'form': form})



@login_required
def reject_donation(request,id):
    if request.method=="POST":
        donation=get_object_or_404(DonationRequest,id=id)
        donation.status="Rejected"
        donation.save()
        messages.error(request,"Donation rejected.")
        return redirect('ngodash')
    return redirect('ngodash')


@login_required
def accept_donation(request,id):
    if request.method=="POST":
        donation=get_object_or_404(DonationRequest,id=id)
        donation.status="Accepted"
        donation.save()
        messages.success(request,"Donation accepted!")
        return redirect('ngodash')
    return redirect('ngodash')



# choice page
@login_required
def choicepage(request):
    return render(request,"registration/choice.html")



# donor views
@login_required
def donordash(request):
    try:
        donor = Donor.objects.get(user=request.user)
    except Donor.DoesNotExist:
        return redirect('donor_register')  # If not registered, go register first

    pending=DonationRequest.objects.filter(donor_name=donor,status="Pending")
    accepted=DonationRequest.objects.filter(donor_name=donor,status="Accepted")
    rejected=DonationRequest.objects.filter(donor_name=donor,status="Rejected")

    return render(request,'registration/donor_dash.html',{
        'donor_name':donor,
        'pending':pending,
        'accepted':accepted,
        'rejected':rejected
    })


@login_required
def donor_register(request):
    if request.method=="POST":
        form=DonorRegistration(request.POST)
        if form.is_valid():
            d=form.save(commit=False)
            d.user=request.user
            d.save()
            return redirect('donordash')
    else:
        form=DonorRegistration()
    return render(request,'registration/donor_register.html',{'form':form})


def donate(request):
    try:
        donor = Donor.objects.get(user=request.user)
    except Donor.DoesNotExist:
        messages.error(request, "Please register as a donor before making a donation.")
        return redirect('donor_register')
    
    if request.method=="POST":
        form=DonationRequestForm(request.POST)
        if form.is_valid():
            don=form.save(commit=False)
            don.donor_name=donor
            don.status="Pending"
            don.save()
            messages.success(request,"Donation submitted successfully!")
            return redirect('donordash')
    else:
        form=DonationRequestForm()
    
    return render(request,"registration/donate.html",{'form':form})


# volunteer views
def volunteer_profile_register(request):
    is_registered = Volunteer.objects.filter(user=request.user).exists()

    if request.method == "POST":
        form = VolunteerRegistration(request.POST)
        if form.is_valid():
            v = form.save(commit=False)
            v.user = request.user
            v.save()
            messages.success(request, "Volunteer Registered Successfully!")
            return redirect('volunteerdash')
    else:
        form = VolunteerRegistration()

    return render(request, "registration/volunteer_register.html", {
        'form': form,
        'is_registered': is_registered
    })


def volunteerdash(request):
    
    try:
        volunteer = Volunteer.objects.get(user=request.user)
    except Volunteer.DoesNotExist:
        return redirect('volunteer_register_view')  # If not registered, go register first
    
    if request.method == 'POST':
        donation_id = request.POST.get('donation_id')
        action = request.POST.get('action')
        donation = DonationRequest.objects.get(id=donation_id)

        if action == 'claim':
            donation.volunteer = volunteer
            donation.status = 'Claimed'
            donation.save()
        elif action == 'deliver':
            donation.status = 'Delivered'
            donation.save()

        return redirect('volunteerdash')

    # fetch data for 3 sections
    claimable = DonationRequest.objects.filter(status='Accepted', volunteer__isnull=True)
    picked_up = DonationRequest.objects.filter(status='Claimed', volunteer=volunteer)
    delivered = DonationRequest.objects.filter(status='Delivered', volunteer=volunteer)

    return render(request, 'registration/volunteer_dash.html', {
        'claimable': claimable,
        'picked_up': picked_up,
        'delivered': delivered,
        'volunteer': volunteer
    })



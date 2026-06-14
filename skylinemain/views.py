from django.shortcuts import render, redirect
from django.contrib import messages
from booking.models import BookingEnquiry
   

def home(request):
    # Check if the user clicked the submit button
    if request.method == "POST":
        
        # 1. Catch the data using the 'name' attributes from your HTML inputs
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        service = request.POST.get('service')
        travel_date = request.POST.get('travel_date')
        origin = request.POST.get('origin')
        destination = request.POST.get('destination')
        message_text = request.POST.get('message')

        # 2. Basic Safety Check: Ensure the required fields aren't empty
        if name and phone and service:
            
            # 3. Create a new database entry
            enquiry = BookingEnquiry(
                full_name=name,
                phone=phone,
                service_needed=service,
                # If they didn't pick a date, save as None so the DB doesn't crash
                travel_date=travel_date if travel_date else None, 
                origin=origin,
                destination=destination,
                message=message_text
            )
            enquiry.save() # This actually writes it to the database!

            # 4. Show a success alert and refresh the page to clear the form
            messages.success(request, "Your booking enquiry has been sent! We will contact you shortly.")
            return redirect('home')  # Make sure your urls.py path has name='home'
            
        else:
            messages.error(request, "Please fill in your Name, Phone, and Service Needed.")

    # If it's a normal visit (GET request), just show the page
    return render(request, 'home.html') # Change 'index.html' if your file is named differently

def privacy_policy(request):

    return render(request, 'privacy.html')

def about_us(request):
    return render(request,'about.html')
def disclaimer(request):
    return render(request,'disclaimer.html')
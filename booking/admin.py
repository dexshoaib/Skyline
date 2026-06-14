from django.contrib import admin
from .models import BookingEnquiry

# Register your models here.
class BookingAdmin(admin.ModelAdmin):
    list_display=('full_name','phone','service_needed','travel_date','origin','destination','message')
    search_fields=('full_name','origin','destination','phone','service_needed')

admin.site.register(BookingEnquiry,BookingAdmin)
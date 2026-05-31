from django.contrib import admin
from .models import Category, Organization, Event, Registration, UserProfile, SavedEvent

admin.site.register(Category)
admin.site.register(Organization)
admin.site.register(Event)
admin.site.register(Registration)
admin.site.register(UserProfile)
admin.site.register(SavedEvent)

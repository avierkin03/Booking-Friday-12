from django.contrib import admin
from rooms.models import Category, Room, Booking

admin.site.register(Category)
admin.site.register(Room)
admin.site.register(Booking)
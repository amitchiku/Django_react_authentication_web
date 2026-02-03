from django.contrib import admin
from .models import User, Profile   # ✅ relative import


class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'full_name', 'date', 'country')  


admin.site.register(User)
admin.site.register(Profile, ProfileAdmin)

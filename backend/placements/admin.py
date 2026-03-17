from django.contrib import admin
from .models import User, Organization, InternshipPlacement, WeeklyLog

admin.site.register(User)
admin.site.register(Organization)
admin.site.register(InternshipPlacement)
admin.site.register(WeeklyLog)

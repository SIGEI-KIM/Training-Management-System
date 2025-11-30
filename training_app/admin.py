from django.contrib import admin
from .models import Course, Trainer, Announcement

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['title', 'duration']
    search_fields = ['title', 'description']

@admin.register(Trainer)
class TrainerAdmin(admin.ModelAdmin):
    list_display = ['name', 'experience_years']
    search_fields = ['name', 'bio']

@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ['title', 'date_posted']
    search_fields = ['title', 'message']
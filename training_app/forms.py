from django import forms
from .models import Course, Trainer, Announcement

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['title', 'description', 'duration']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

class TrainerForm(forms.ModelForm):
    class Meta:
        model = Trainer
        fields = ['name', 'bio', 'experience_years']
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4}),
        }

class AnnouncementForm(forms.ModelForm):
    class Meta:
        model = Announcement
        fields = ['title', 'message']
        widgets = {
            'message': forms.Textarea(attrs={'rows': 4}),
        }
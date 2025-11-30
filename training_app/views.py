from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView
from django.contrib import messages
from .models import Course, Trainer, Announcement
from .forms import CourseForm, TrainerForm, AnnouncementForm

def home(request):
    context = {
        'courses_count': Course.objects.count(),
        'trainers_count': Trainer.objects.count(),
        'announcements_count': Announcement.objects.count(),
    }
    return render(request, 'training_app/home.html', context)

# Course Views
class CourseListView(ListView):
    model = Course
    template_name = 'training_app/course_list.html'
    context_object_name = 'courses'

class CourseDetailView(DetailView):
    model = Course
    template_name = 'training_app/course_detail.html'

class CourseCreateView(CreateView):
    model = Course
    form_class = CourseForm
    template_name = 'training_app/course_form.html'
    success_url = '/courses/'
    
    def form_valid(self, form):
        messages.success(self.request, 'Course created successfully!')
        return super().form_valid(form)

# Trainer Views
class TrainerListView(ListView):
    model = Trainer
    template_name = 'training_app/trainer_list.html'
    context_object_name = 'trainers'

class TrainerDetailView(DetailView):
    model = Trainer
    template_name = 'training_app/trainer_detail.html'

class TrainerCreateView(CreateView):
    model = Trainer
    form_class = TrainerForm
    template_name = 'training_app/trainer_form.html'
    success_url = '/trainers/'
    
    def form_valid(self, form):
        messages.success(self.request, 'Trainer created successfully!')
        return super().form_valid(form)

# Announcement Views
class AnnouncementListView(ListView):
    model = Announcement
    template_name = 'training_app/announcement_list.html'
    context_object_name = 'announcements'

class AnnouncementDetailView(DetailView):
    model = Announcement
    template_name = 'training_app/announcement_detail.html'

class AnnouncementCreateView(CreateView):
    model = Announcement
    form_class = AnnouncementForm
    template_name = 'training_app/announcement_form.html'
    success_url = '/announcements/'
    
    def form_valid(self, form):
        messages.success(self.request, 'Announcement created successfully!')
        return super().form_valid(form)
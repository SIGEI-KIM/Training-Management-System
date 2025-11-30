from django.db import models
from django.urls import reverse

class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    duration = models.IntegerField(help_text="Duration in hours")

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('course_detail', args=[str(self.id)])

class Trainer(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField()
    experience_years = models.IntegerField()

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('trainer_detail', args=[str(self.id)])

class Announcement(models.Model):
    title = models.CharField(max_length=200)
    message = models.TextField()
    date_posted = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('announcement_detail', args=[str(self.id)])

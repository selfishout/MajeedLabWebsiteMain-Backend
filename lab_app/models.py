from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone
import random

# Create your models here.

class HomePageContent(models.Model):
    lab_name = models.CharField(max_length=255)
    overview = models.TextField()

    def __str__(self):
        return self.lab_name
    
class bannerImage(models.Model):
    image = models.ImageField(upload_to='banners/')
    caption = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return self.caption if self.caption else f"Banner Image {self.id}"
    
class labInfo(models.Model):
    lab_focus = models.CharField(max_length=255, help_text='lab focus areas like agricultural robotics, CEA, AI in agriculture')
    lab_description = models.TextField(help_text='Description of the lab and its focus areas')
    def __str__(self):
        return self.lab_name
    
class ResearchArea(models.Model):
    title = models.CharField(max_length=255, help_text='Title of the research area')
    description = models.TextField(help_text='Description of the research area')
    is_active = models.BooleanField(default=True, help_text='Is this research area currently active?')

    def __str__(self):
        return self.title

class Publication(models.Model):
    title = models.CharField(max_length=500, help_text='Title of the publication')
    authors = models.CharField(max_length=1000, help_text='Authors of the publication')
    journal = models.CharField(max_length=255, blank=True, null=True, help_text='Journal or conference name')
    year = models.IntegerField(blank=True, null=True, help_text='Year of publication')
    link = models.URLField(blank=True, null=True, help_text='External link to the publication')
    pdf = models.FileField(upload_to='publications/pdfs/', blank=True, null=True, help_text='PDF of the publication', max_length=500)
    abstract = models.TextField(blank=True, null=True, help_text='Abstract or summary of the publication')

    def __str__(self):
        return self.title
    
class Projects(models.Model):
    title = models.CharField(max_length=255, help_text='Title of the project')
    description = models.TextField(help_text='Description of the project')
    is_active = models.BooleanField(default=True, help_text='Is this project currently active?')

    def __str__(self):
        return self.title

class Professor(models.Model):
    name = models.CharField(max_length=255, help_text='Name of the professor')
    designation = models.CharField(max_length=255, help_text='Designation of the professor', default='Assisstant Professor')
    bio = models.TextField(help_text='Short bio of the professor')
    short_bio = models.TextField(help_text='Short bio of the professor')
    email = models.EmailField(help_text='Email address of the professor')
    affiliation = models.CharField(max_length=255, help_text='Affiliation of the professor')
    image_lab = models.ForeignKey('LabImage', null=True, blank=True, on_delete=models.SET_NULL, related_name='+', help_text='Image of the professor (DB)')
    # Social media and additional links
    github = models.URLField(blank=True, null=True, help_text='GitHub profile link')
    linkedin = models.URLField(blank=True, null=True, help_text='LinkedIn profile link')
    website = models.URLField(blank=True, null=True, help_text='Personal website link')
    google_scholar = models.URLField(blank=True, null=True, help_text='Google Scholar profile link')

    def __str__(self):
        return self.name

ROLE_CHOICES = [
    ('Professor', 'Professor'),
    ('Student', 'Student'),
]

class Student(models.Model):
    ROLE_CHOICES = [
        ('Student', 'Student'),
        ('Professor', 'Professor'),
    ]
    
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='Student', help_text='Role of the person')
    name = models.CharField(max_length=255, help_text='Name of the student')
    email = models.EmailField(help_text='Email address of the student')
    designation = models.CharField(max_length=255, help_text='Designation of the student')
    research_interests = models.TextField(blank=True, help_text='Research interests of the student')
    is_active = models.BooleanField(default=True, help_text='Whether the student is currently active')
    is_alumni = models.BooleanField(default=False, help_text='Whether the student is an alumni')
    start_date = models.DateField(null=True, blank=True, help_text='Start date of the student')
    end_date = models.DateField(null=True, blank=True, help_text='End date of the student')
    bio = models.TextField(help_text='Bio of the student')
    image_lab = models.ForeignKey('LabImage', null=True, blank=True, on_delete=models.SET_NULL, related_name='+', help_text='Image of the student (DB)')
    cv_lab = models.ForeignKey('LabFile', null=True, blank=True, on_delete=models.SET_NULL, related_name='+', help_text='CV of the student (DB)')
    # Social media and additional links
    github = models.URLField(blank=True, null=True, help_text='GitHub profile link')
    linkedin = models.URLField(blank=True, null=True, help_text='LinkedIn profile link')
    website = models.URLField(blank=True, null=True, help_text='Personal website link')
    google_scholar = models.URLField(blank=True, null=True, help_text='Google Scholar profile link')

    def __str__(self):
        return self.name
    
    
class NewsandEvents(models.Model):
    title = models.CharField(max_length=255, help_text='Title of the news or event')
    description = models.TextField(help_text='Description of the news or event')
    date = models.DateField(help_text='Date of the news or event')
    link = models.URLField(blank=True, null=True, help_text='Link to more information about the news or event')

    def __str__(self):
        return self.title

class careerOpportunities(models.Model):
    title = models.CharField(max_length=255, help_text='Title of the career opportunity')
    description = models.TextField(help_text='Description of the career opportunity')
    how_to_apply = models.TextField(help_text='How to apply for the career opportunity')
    link = models.URLField(blank=True, null=True, help_text='Link to more information about the career opportunity')

    def __str__(self):
        return self.title

class LabLocation(models.Model):
    address = models.CharField(max_length=255, help_text='Address of the lab location')
    latitude = models.FloatField(help_text='Latitude of the lab location')
    longitude = models.FloatField(help_text='Longitude of the lab location')
    map_link = models.URLField(blank=True, null=True, help_text='Link to the map location')

    def __str__(self):
        return self.address
    
class UniversityInfo(models.Model):
    name = models.CharField(max_length=255, help_text='Name of the university')
    address = models.CharField(max_length=255, help_text='Address of the university')
    website = models.URLField(help_text='Website of the university')

    def __str__(self):
        return self.name

class AboutLab(models.Model):
    title = models.CharField(max_length=200, default="About Our Lab")
    overview = models.TextField()
    research_areas = models.TextField(help_text="Comma-separated list or markdown")
    projects = models.TextField(help_text="Comma-separated list or markdown")
    facilities = models.TextField(blank=True)
    collaborations = models.TextField(blank=True)
    contact_info = models.TextField()
    main_image = models.ImageField(upload_to='about_lab/', blank=True, null=True)
    project_image = models.ImageField(upload_to='about_lab/', blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

class AboutSection(models.Model):
    about_lab = models.ForeignKey(AboutLab, related_name='sections', on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    order = models.PositiveIntegerField(default=0, help_text='Order of this section on the About page')

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return self.title

class AboutSectionImage(models.Model):
    section = models.ForeignKey(AboutSection, related_name='images', on_delete=models.CASCADE)
    image_lab = models.ForeignKey('LabImage', null=True, blank=True, on_delete=models.SET_NULL, related_name='+')

class AboutSubSection(models.Model):
    section = models.ForeignKey(AboutSection, related_name='subsections', on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    order = models.PositiveIntegerField(default=0, help_text='Order of this sub-section')

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return self.title

class AboutSubSectionImage(models.Model):
    subsection = models.ForeignKey(AboutSubSection, related_name='images', on_delete=models.CASCADE)
    image_lab = models.ForeignKey('LabImage', null=True, blank=True, on_delete=models.SET_NULL, related_name='+')

class News(models.Model):
    title = models.CharField(max_length=300)
    date = models.DateField()
    description = models.TextField()
    link = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.title

class Event(models.Model):
    title = models.CharField(max_length=300)
    date = models.DateField()
    description = models.TextField()
    link = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.title

class LoginCode(models.Model):
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    code = models.CharField(max_length=8)
    created_at = models.DateTimeField(default=timezone.now)
    is_used = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.email} - {self.code}"

class LabImage(models.Model):
    name = models.CharField(max_length=255)
    image_data = models.BinaryField()
    content_type = models.CharField(max_length=50)  # e.g., 'image/png'

    def __str__(self):
        return self.name

class LabFile(models.Model):
    name = models.CharField(max_length=255)
    file_data = models.BinaryField()
    content_type = models.CharField(max_length=100)
    def __str__(self):
        return self.name
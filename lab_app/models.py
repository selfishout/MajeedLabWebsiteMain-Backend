from django.db import models

# Create your models here.

from django.db import models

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
    title = models.CharField(max_length=255, help_text='Title of the publication')
    authors = models.CharField(max_length=255, help_text='Authors of the publication')
    journal = models.CharField(max_length=255, help_text='Journal name')
    year = models.IntegerField(help_text='Year of publication')
    link = models.URLField(help_text='Link to the publication')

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
    image = models.ImageField(upload_to='professors/', blank=True, null=True, help_text='Image of the professor')

    def __str__(self):
        return self.name

class Student(models.Model):
    name = models.CharField(max_length=255, help_text='Name of the student')
    designation = models.CharField(max_length=255, help_text='Designation of the student')
    research_interests = models.TextField(help_text='Research interests of the student')
    is_active = models.BooleanField(default=True, help_text='Is this student currently active?')
    is_alumni = models.BooleanField(default=False, help_text='Is this student an alumni?')
    start_date = models.DateField(help_text='Start date of the student in the lab')
    end_date = models.DateField(blank=True, null=True, help_text='End date of the student in the lab')
    bio = models.TextField(help_text='Short bio of the student')
    email = models.EmailField(help_text='Email address of the student')
    image = models.ImageField(upload_to='students/', blank=True, null=True, help_text='Image of the student')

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
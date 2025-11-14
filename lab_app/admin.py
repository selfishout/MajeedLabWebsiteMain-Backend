from django.contrib import admin
from .models import AboutLab, News, Event, LabImage, LabFile, Student, Professor

# Register your models here.
admin.site.register(AboutLab)
admin.site.register(News)
admin.site.register(Event)
admin.site.register(LabImage)
admin.site.register(LabFile)
admin.site.register(Student)
admin.site.register(Professor)

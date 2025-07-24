from django.core.management.base import BaseCommand
from lab_app.models import AboutLab, AboutSection, AboutSectionImage, AboutSubSection, AboutSubSectionImage
from django.core.files.base import ContentFile
import requests

SAMPLE_IMAGES = [
    'https://images.unsplash.com/photo-1506744038136-46273834b3fb?auto=format&fit=crop&w=800&q=80',
    'https://images.unsplash.com/photo-1464983953574-0892a716854b?auto=format&fit=crop&w=800&q=80',
    'https://images.unsplash.com/photo-1519125323398-675f0ddb6308?auto=format&fit=crop&w=800&q=80',
    'https://images.unsplash.com/photo-1465101046530-73398c7f28ca?auto=format&fit=crop&w=800&q=80',
    'https://images.unsplash.com/photo-1500534314209-a25ddb2bd429?auto=format&fit=crop&w=800&q=80',
]

class Command(BaseCommand):
    help = 'Populate About Lab with sample sections, sub-sections, and images.'

    def handle(self, *args, **options):
        # Create or get AboutLab
        about, _ = AboutLab.objects.get_or_create(pk=1, defaults={
            'title': 'About Our Lab',
            'overview': 'We advance science and technology in robotics and AI for agriculture.',
            'research_areas': 'Robotics, Computer Vision, Smart Farming',
            'projects': 'Smart Greenhouse, Autonomous Tractor',
            'facilities': 'Lab, Greenhouse, Field',
            'collaborations': 'Industry, Academia',
            'contact_info': 'lab@example.com',
        })
        about.sections.all().delete()
        # Section 1
        s1 = AboutSection.objects.create(about_lab=about, title='Our Mission', description='We aim to advance science and technology in robotics and AI for agriculture.', order=1)
        self.add_image(s1, SAMPLE_IMAGES[0])
        sub1 = AboutSubSection.objects.create(section=s1, title='Community Impact', description='We work with local communities to improve agriculture.', order=1)
        self.add_sub_image(sub1, SAMPLE_IMAGES[1])
        sub2 = AboutSubSection.objects.create(section=s1, title='Sustainability', description='Our research focuses on sustainable solutions.', order=2)
        self.add_sub_image(sub2, SAMPLE_IMAGES[2])
        # Section 2
        s2 = AboutSection.objects.create(about_lab=about, title='Research Areas', description='Our research covers robotics, computer vision, and smart farming.', order=2)
        self.add_image(s2, SAMPLE_IMAGES[3])
        sub3 = AboutSubSection.objects.create(section=s2, title='Robotics', description='Robotics for precision agriculture.', order=1)
        self.add_sub_image(sub3, SAMPLE_IMAGES[4])
        sub4 = AboutSubSection.objects.create(section=s2, title='AI & Data', description='AI and data-driven farming.', order=2)
        # Section 3
        s3 = AboutSection.objects.create(about_lab=about, title='Projects', description='We run multiple projects in collaboration with industry and academia.', order=3)
        self.add_image(s3, SAMPLE_IMAGES[1])
        sub5 = AboutSubSection.objects.create(section=s3, title='Smart Greenhouse', description='Automated greenhouse project.', order=1)
        sub6 = AboutSubSection.objects.create(section=s3, title='Autonomous Tractor', description='Self-driving tractor project.', order=2)
        self.stdout.write(self.style.SUCCESS('Sample About Lab data created!'))

    def add_image(self, section, url):
        resp = requests.get(url)
        if resp.status_code == 200:
            img_name = url.split('/')[-1].split('?')[0]
            AboutSectionImage.objects.create(
                section=section,
                image=ContentFile(resp.content, name=img_name)
            )

    def add_sub_image(self, subsection, url):
        resp = requests.get(url)
        if resp.status_code == 200:
            img_name = url.split('/')[-1].split('?')[0]
            AboutSubSectionImage.objects.create(
                subsection=subsection,
                image=ContentFile(resp.content, name=img_name)
            ) 
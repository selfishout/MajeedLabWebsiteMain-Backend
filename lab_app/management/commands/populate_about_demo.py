from django.core.management.base import BaseCommand
from lab_app.models import AboutLab, AboutSection, AboutSubSection, LabImage, AboutSectionImage, AboutSubSectionImage, News, Event
import os
from django.conf import settings

class Command(BaseCommand):
    help = 'Populate About page with demo content for testing'

    def handle(self, *args, **options):
        self.stdout.write('Starting to populate About page with demo content...')
        
        # Get or create AboutLab instance
        about_lab, created = AboutLab.objects.get_or_create(
            id=1,
            defaults={
                'title': 'About Our Research Lab',
                'description': 'Welcome to our cutting-edge research laboratory focused on agricultural robotics and sustainable farming technologies.'
            }
        )
        
        if created:
            self.stdout.write('Created new AboutLab instance')
        else:
            self.stdout.write('Using existing AboutLab instance')
        
        # Clear existing sections, images, and subsections
        AboutSectionImage.objects.all().delete()
        AboutSubSectionImage.objects.all().delete()
        AboutSection.objects.filter(about_lab=about_lab).delete()
        self.stdout.write('Cleared existing sections and images')
        
        # Create demo sections
        sections_data = [
            {
                'title': 'Research Focus',
                'description': 'Our lab specializes in developing innovative agricultural robotics solutions that enhance farming efficiency while promoting environmental sustainability. We combine cutting-edge technology with traditional farming wisdom to create practical solutions for modern agriculture.',
                'order': 1
            },
            {
                'title': 'Our Mission',
                'description': 'To advance agricultural technology through research and development of autonomous farming systems, precision agriculture tools, and sustainable farming practices that benefit both farmers and the environment.',
                'order': 2
            },
            {
                'title': 'Key Technologies',
                'description': 'We work with a wide range of technologies including computer vision, machine learning, robotics, IoT sensors, and data analytics to create intelligent farming solutions.',
                'order': 3
            },
            {
                'title': 'Collaborations',
                'description': 'We actively collaborate with agricultural institutions, technology companies, and farming communities to ensure our research addresses real-world challenges and creates practical solutions.',
                'order': 4
            }
        ]
        
        # Create sections and subsections
        section_objs = []
        subsection_objs = []
        for section_data in sections_data:
            section = AboutSection.objects.create(
                about_lab=about_lab,
                **section_data
            )
            section_objs.append(section)
            self.stdout.write(f'Created section: {section.title}')
            
            # Add subsections based on section type
            if section.title == 'Research Focus':
                subsections = [
                    {
                        'title': 'Autonomous Harvesting',
                        'description': 'Developing robots capable of identifying and harvesting crops with precision and care.',
                        'order': 1
                    },
                    {
                        'title': 'Crop Monitoring',
                        'description': 'Advanced sensor systems for real-time monitoring of crop health and growth conditions.',
                        'order': 2
                    },
                    {
                        'title': 'Soil Analysis',
                        'description': 'Automated soil sampling and analysis systems for optimal crop management.',
                        'order': 3
                    }
                ]
            elif section.title == 'Key Technologies':
                subsections = [
                    {
                        'title': 'Computer Vision',
                        'description': 'Advanced image processing algorithms for crop identification and quality assessment.',
                        'order': 1
                    },
                    {
                        'title': 'Machine Learning',
                        'description': 'AI-powered decision making systems for predictive agriculture and optimization.',
                        'order': 2
                    },
                    {
                        'title': 'Robotics',
                        'description': 'Custom robotic platforms designed for various agricultural tasks and environments.',
                        'order': 3
                    }
                ]
            else:
                subsections = []
            
            # Create subsections
            for sub_data in subsections:
                subsection = AboutSubSection.objects.create(
                    section=section,
                    **sub_data
                )
                subsection_objs.append(subsection)
                self.stdout.write(f'  Created subsection: {subsection.title}')
        
        # Gather all available images
        image_dir = os.path.join(settings.MEDIA_ROOT, 'about_sections')
        image_files = [f for f in os.listdir(image_dir) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
        lab_images = []
        for img_name in image_files:
            img_path = os.path.join(image_dir, img_name)
            with open(img_path, 'rb') as f:
                lab_image = LabImage.objects.create(
                    name=img_name,
                    content_type='image/png' if img_name.endswith('.png') else 'image/jpeg',
                    image_data=f.read()
                )
                lab_images.append(lab_image)
                self.stdout.write(f'Created LabImage: {img_name}')
        
        # Assign images to each section (cycle through images if needed)
        for idx, section in enumerate(section_objs):
            if lab_images:
                img = lab_images[idx % len(lab_images)]
                AboutSectionImage.objects.create(section=section, image_lab=img)
                self.stdout.write(f'Assigned {img.name} to section: {section.title}')
        # Assign images to each subsection (cycle through images if needed)
        for idx, subsection in enumerate(subsection_objs):
            if lab_images:
                img = lab_images[(idx + len(section_objs)) % len(lab_images)]
                AboutSubSectionImage.objects.create(subsection=subsection, image_lab=img)
                self.stdout.write(f'Assigned {img.name} to subsection: {subsection.title}')
        
        # --- Populate News and Events with demo entries ---
        News.objects.all().delete()
        Event.objects.all().delete()
        self.stdout.write('Cleared existing News and Events')
        demo_news = [
            {
                'title': 'Lab Wins Robotics Innovation Award',
                'description': 'Our lab received the 2024 Robotics Innovation Award for our work in autonomous apple harvesting.',
                'date': '2024-05-10',
            },
            {
                'title': 'New Grant for Smart Farming Research',
                'description': 'We have been awarded a major grant to develop next-generation smart farming technologies.',
                'date': '2024-06-15',
            },
            {
                'title': 'Collaboration with AgriTech Inc.',
                'description': 'Announcing a new partnership with AgriTech Inc. to bring our research to commercial farms.',
                'date': '2024-07-01',
            }
        ]
        demo_events = [
            {
                'title': 'Open Lab Day',
                'description': 'Join us for a tour of our facilities and live demonstrations of our agricultural robots.',
                'date': '2024-08-20',
            },
            {
                'title': 'Precision Agriculture Workshop',
                'description': 'A hands-on workshop on the latest in precision agriculture and IoT for farming.',
                'date': '2024-09-12',
            }
        ]
        # Use LabImage for news/event images, cycle if needed
        for idx, news in enumerate(demo_news):
            img = lab_images[idx % len(lab_images)] if lab_images else None
            News.objects.create(
                title=news['title'],
                description=news['description'],
                date=news['date'],
                image_lab=img
            )
            self.stdout.write(f'Created News: {news["title"]}')
        for idx, event in enumerate(demo_events):
            img = lab_images[(idx + len(demo_news)) % len(lab_images)] if lab_images else None
            Event.objects.create(
                title=event['title'],
                description=event['description'],
                date=event['date'],
                image_lab=img
            )
            self.stdout.write(f'Created Event: {event["title"]}')
        
        self.stdout.write(
            self.style.SUCCESS('Successfully populated About page with demo content and images!')
        ) 
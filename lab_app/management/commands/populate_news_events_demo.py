from django.core.management.base import BaseCommand
from lab_app.models import News, Event, LabImage
import os
from django.conf import settings

class Command(BaseCommand):
    help = 'Populate News and Events with demo entries and sample images.'

    def handle(self, *args, **options):
        self.stdout.write('Populating News and Events with demo data...')

        # Clear existing News and Events
        News.objects.all().delete()
        Event.objects.all().delete()
        self.stdout.write('Cleared existing News and Events')

        # Gather all available images from about_sections
        image_dir = os.path.join(settings.MEDIA_ROOT, 'about_sections')
        image_files = [f for f in os.listdir(image_dir) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
        lab_images = []
        apple_robot_img = None
        for img_name in image_files:
            img_path = os.path.join(image_dir, img_name)
            with open(img_path, 'rb') as f:
                lab_image = LabImage.objects.create(
                    name=img_name,
                    content_type='image/png' if img_name.endswith('.png') else 'image/jpeg',
                    image_data=f.read()
                )
                lab_images.append(lab_image)
                if img_name == 'apple_robot.png':
                    apple_robot_img = lab_image
                self.stdout.write(f'Created LabImage: {img_name}')

        # Demo News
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
        # Demo Events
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
        # Create News
        for idx, news in enumerate(demo_news):
            img = apple_robot_img or (lab_images[idx % len(lab_images)] if lab_images else None)
            News.objects.create(
                title=news['title'],
                description=news['description'],
                date=news['date'],
                image=img.name if img else None
            )
            self.stdout.write(f'Created News: {news["title"]} with image {img.name if img else "None"}')
        # Create Events
        for idx, event in enumerate(demo_events):
            img = apple_robot_img or (lab_images[(idx + len(demo_news)) % len(lab_images)] if lab_images else None)
            Event.objects.create(
                title=event['title'],
                description=event['description'],
                date=event['date'],
                image=img.name if img else None
            )
            self.stdout.write(f'Created Event: {event["title"]} with image {img.name if img else "None"}')
        self.stdout.write(self.style.SUCCESS('Successfully populated News and Events with demo data and images!')) 
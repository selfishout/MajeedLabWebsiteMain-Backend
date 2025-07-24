from django.core.management.base import BaseCommand
from lab_app.models import News, Event
from datetime import date, timedelta

class Command(BaseCommand):
    help = 'Populate the News and Event models with sample data.'

    def handle(self, *args, **options):
        News.objects.all().delete()
        Event.objects.all().delete()

        news_samples = [
            {
                'title': 'Lab Receives National Robotics Award',
                'date': date.today() - timedelta(days=2),
                'description': 'Our lab was honored with the National Robotics Award for innovation in agricultural automation.',
                'link': 'https://example.com/news/robotics-award',
                'image': None,
            },
            {
                'title': 'New Research Grant Announced',
                'date': date.today() - timedelta(days=10),
                'description': 'We have secured a new research grant to develop AI-powered fruit sorting systems.',
                'link': 'https://example.com/news/research-grant',
                'image': None,
            },
            {
                'title': 'Lab Welcomes New PhD Students',
                'date': date.today() - timedelta(days=20),
                'description': 'Three new PhD students have joined our team to work on precision agriculture projects.',
                'link': '',
                'image': None,
            },
        ]

        event_samples = [
            {
                'title': 'International AgriTech Conference',
                'date': date.today() + timedelta(days=7),
                'description': 'Join us at the International AgriTech Conference where our team will present the latest research.',
                'link': 'https://example.com/events/agritech-conference',
                'image': None,
            },
            {
                'title': 'Open Lab Day',
                'date': date.today() + timedelta(days=30),
                'description': 'We invite students and industry partners to visit our lab and see our robots in action.',
                'link': '',
                'image': None,
            },
            {
                'title': 'Annual Robotics Workshop',
                'date': date.today() + timedelta(days=60),
                'description': 'Hands-on workshop for students interested in agricultural robotics and AI.',
                'link': 'https://example.com/events/robotics-workshop',
                'image': None,
            },
        ]

        for n in news_samples:
            News.objects.create(**n)
        for e in event_samples:
            Event.objects.create(**e)

        self.stdout.write(self.style.SUCCESS('Sample News and Events populated.')) 
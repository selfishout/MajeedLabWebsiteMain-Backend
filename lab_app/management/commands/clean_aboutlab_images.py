from django.core.management.base import BaseCommand
from lab_app.models import AboutSectionImage, AboutSubSectionImage
from django.core.management import call_command

class Command(BaseCommand):
    help = 'Clean up broken About Lab image references and repopulate with correct images.'

    def handle(self, *args, **options):
        # Delete broken AboutSectionImage objects
        broken_section_imgs = AboutSectionImage.objects.filter(image__contains='http:') | AboutSectionImage.objects.filter(image__contains='https:')
        count_section = broken_section_imgs.count()
        broken_section_imgs.delete()
        # Delete broken AboutSubSectionImage objects
        broken_sub_imgs = AboutSubSectionImage.objects.filter(image__contains='http:') | AboutSubSectionImage.objects.filter(image__contains='https:')
        count_sub = broken_sub_imgs.count()
        broken_sub_imgs.delete()
        self.stdout.write(self.style.SUCCESS(f'Deleted {count_section} broken section images and {count_sub} broken sub-section images.'))
        # Repopulate with correct images
        call_command('populate_aboutlab')
        self.stdout.write(self.style.SUCCESS('Repopulated About Lab sample data with correct images.')) 
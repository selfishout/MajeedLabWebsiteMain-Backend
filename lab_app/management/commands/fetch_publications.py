from django.core.management.base import BaseCommand
from lab_app.models import Publication
from scholarly import scholarly

GOOGLE_SCHOLAR_USER_ID = 'HueofWEAAAAJ'

class Command(BaseCommand):
    help = 'Fetch and populate publications from a Google Scholar profile.'

    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE(f'Fetching publications for user: {GOOGLE_SCHOLAR_USER_ID}'))
        author = scholarly.search_author_id(GOOGLE_SCHOLAR_USER_ID)
        author = scholarly.fill(author, sections=['publications'])
        publications = author.get('publications', [])
        count = 0
        for pub in publications:
            pub_filled = scholarly.fill(pub)
            title = pub_filled.get('bib', {}).get('title', '').strip()
            if not title:
                continue
            # Avoid duplicates by title
            if Publication.objects.filter(title=title).exists():
                continue
            authors = pub_filled.get('bib', {}).get('author', '')
            journal = pub_filled.get('bib', {}).get('journal', '')
            year = pub_filled.get('bib', {}).get('pub_year', None)
            link = pub_filled.get('pub_url', '')
            abstract = pub_filled.get('bib', {}).get('abstract', '')
            Publication.objects.create(
                title=title,
                authors=authors,
                journal=journal,
                year=year if year else None,
                link=link,
                abstract=abstract,
            )
            count += 1
            self.stdout.write(self.style.SUCCESS(f'Added: {title}'))
        self.stdout.write(self.style.SUCCESS(f'Imported {count} new publications.')) 
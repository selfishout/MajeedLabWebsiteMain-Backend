# Simple migration to add social media fields

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('lab_app', '0022_remove_aboutsectionimage_image_and_more'),
    ]

    operations = [
        migrations.AddField(
            model_name='professor',
            name='github',
            field=models.URLField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name='professor',
            name='linkedin',
            field=models.URLField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name='professor',
            name='website',
            field=models.URLField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name='professor',
            name='google_scholar',
            field=models.URLField(blank=True, null=True),
        ),
    ]

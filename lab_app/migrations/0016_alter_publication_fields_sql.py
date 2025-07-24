from django.db import migrations

class Migration(migrations.Migration):
    dependencies = [
        ('lab_app', '0015_fix_publication_field_lengths'),
    ]

    operations = [
        migrations.RunSQL(
            sql=[
                """
                ALTER TABLE lab_app_publication ALTER COLUMN title TYPE varchar(500);
                ALTER TABLE lab_app_publication ALTER COLUMN authors TYPE varchar(1000);
                """
            ],
            reverse_sql=[
                """
                ALTER TABLE lab_app_publication ALTER COLUMN title TYPE varchar(200);
                ALTER TABLE lab_app_publication ALTER COLUMN authors TYPE varchar(200);
                """
            ]
        ),
    ] 
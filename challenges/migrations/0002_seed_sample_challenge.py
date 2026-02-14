from django.db import migrations


def create_sample_data(apps, schema_editor):
    Category = apps.get_model('challenges', 'Category')
    Challenge = apps.get_model('challenges', 'Challenge')

    web_category, _ = Category.objects.get_or_create(name='Web Exploitation')
    Challenge.objects.get_or_create(
        title='Preview Warmup',
        defaults={
            'description': 'Find the hidden flag in the page source. This sample challenge helps verify the UI preview is working.',
            'category': web_category,
            'points': 50,
            'flag': 'CTF{preview_working}',
            'is_active': True,
        },
    )


def remove_sample_data(apps, schema_editor):
    Challenge = apps.get_model('challenges', 'Challenge')
    Challenge.objects.filter(title='Preview Warmup').delete()


class Migration(migrations.Migration):

    dependencies = [
        ('challenges', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_sample_data, remove_sample_data),
    ]

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("core", "0003_sitesettings_enable_notifications"),
    ]

    operations = [
        migrations.AddField(
            model_name="sitesettings",
            name="map_embed",
            field=models.TextField(blank=True, verbose_name="Google Maps iframe yoki embed URL"),
        ),
    ]

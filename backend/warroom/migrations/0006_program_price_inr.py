from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('warroom', '0005_videotopic_batches'),
    ]

    operations = [
        migrations.AddField(
            model_name='program',
            name='price_inr',
            field=models.PositiveIntegerField(
                null=True,
                blank=True,
                help_text='Course price in INR. Leave blank for free/public programs.',
            ),
        ),
    ]

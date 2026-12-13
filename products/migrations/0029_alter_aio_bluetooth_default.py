from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('products', '0028_alter_aio_defaults'),
    ]

    operations = [
        migrations.AlterField(
            model_name='aio',
            name='bluetooth',
            field=models.BooleanField(default=True, verbose_name='Bluetooth'),
        ),
    ]

import re

from django.db import migrations, models


def normalize_sodimm(apps, schema_editor):
    """Eski "SODIMM" yozuvlarini yagona "SO-DIMM" ko'rinishiga keltiradi."""
    RAM = apps.get_model('products', 'RAM')
    RAM.objects.filter(form_factor='SODIMM').update(form_factor='SO-DIMM')
    for ram in RAM.objects.all():
        new_name = re.sub(r'(?i)sodimm', 'SO-DIMM', ram.name or '')
        if new_name != ram.name:
            ram.name = new_name
            ram.save(update_fields=['name'])


class Migration(migrations.Migration):

    dependencies = [
        ('products', '0029_alter_aio_bluetooth_default'),
    ]

    operations = [
        migrations.AlterField(
            model_name='ram',
            name='form_factor',
            field=models.CharField(choices=[('DIMM', 'DIMM'), ('SO-DIMM', 'SO-DIMM')],
                                   default='DIMM', max_length=8,
                                   verbose_name='Form-faktor'),
        ),
        migrations.RunPython(normalize_sodimm, migrations.RunPython.noop),
    ]

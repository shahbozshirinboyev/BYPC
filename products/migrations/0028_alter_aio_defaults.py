from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('products', '0027_alter_case_options_alter_cooler_options_and_more'),
    ]

    operations = [
        migrations.AlterField(
            model_name='aio',
            name='chipset',
            field=models.CharField(choices=[('H61', 'H61'), ('H81', 'H81'), ('H410', 'H410'),
                                            ('H510', 'H510'), ('H610', 'H610')],
                                   default='H61', max_length=10, verbose_name='Chipset'),
        ),
        migrations.AlterField(
            model_name='aio',
            name='m2_slots',
            field=models.PositiveIntegerField(choices=[(0, '0'), (1, '1'), (2, '2')],
                                              default=1, verbose_name='NVME M.2 Slot soni'),
        ),
        migrations.AlterField(
            model_name='aio',
            name='ram_type',
            field=models.CharField(choices=[('DDR3', 'DDR3'), ('DDR4', 'DDR4'), ('DDR5', 'DDR5')],
                                   default='DDR3', max_length=10, verbose_name='RAM turi'),
        ),
    ]

"""Mahsulot modellari.

Bu ilovada faqat katalog mahsulotlari saqlanadi:
CPU, AIO, MB, RAM, COOLER, GPU, SSD, HDD, PSU, CASE, MONITOR,
PRINTER, KB&M, HEADSET.

Jadvallar nomi (`db_table`) eski `builder_*` nomlarida qoldirilgan —
shu tufayli mavjud mahsulotlar va ularning ID'lari saqlanib qoladi.
"""
from django.db import models


SOCKET_CHOICES = [
    ("LGA1155", "LGA1155"), ("LGA1150", "LGA1150"), ("LGA1151", "LGA1151"),
    ("LGA1200", "LGA1200"), ("LGA1700", "LGA1700"), ("LGA1851", "LGA1851"),
    ("AM4", "AM4"), ("AM5", "AM5"),
]
RAM_CHOICES = [("DDR3", "DDR3"), ("DDR4", "DDR4"), ("DDR5", "DDR5")]
RAM_FORM_CHOICES = [("DIMM", "DIMM"), ("SO-DIMM", "SO-DIMM")]
RAM_MODULE_CHOICES = [(1, "1 ta"), (2, "2 ta")]
CPU_MEMORY_TYPE_CHOICES = [
    ("", "—"),
    ("DDR3", "DDR3"), ("DDR4", "DDR4"), ("DDR5", "DDR5"),
    ("DDR4/DDR5", "DDR4 / DDR5"),
]
CPU_GPU_CHOICES = [
    ("", "None"),
    ("Intel HD Graphics 2000", "Intel HD Graphics 2000"),
    ("Intel HD Graphics 2500", "Intel HD Graphics 2500"),
    ("Intel HD Graphics 3000", "Intel HD Graphics 3000"),
    ("Intel HD Graphics 4000", "Intel HD Graphics 4000"),
    ("Intel HD Graphics 4600", "Intel HD Graphics 4600"),
    ("Intel HD Graphics 530", "Intel HD Graphics 530"),
    ("Intel UHD Graphics 630", "Intel UHD Graphics 630"),
    ("Intel UHD Graphics 730", "Intel UHD Graphics 730"),
    ("Intel UHD Graphics 750", "Intel UHD Graphics 750"),
    ("Intel UHD Graphics 770", "Intel UHD Graphics 770"),
    ("Intel Graphics (Xe-LPG)", "Intel Graphics (Xe-LPG)"),
    ("AMD Radeon Vega 3", "AMD Radeon Vega 3"),
    ("AMD Radeon Vega 8", "AMD Radeon Vega 8"),
    ("AMD Radeon Vega 11", "AMD Radeon Vega 11"),
    ("AMD Radeon Graphics (RDNA 2)", "AMD Radeon Graphics (RDNA 2)"),
    ("AMD Radeon 760M", "AMD Radeon 760M"),
    ("AMD Radeon 780M", "AMD Radeon 780M"),
]
MB_FORM_CHOICES = [("ATX", "ATX"), ("Micro-ATX", "Micro-ATX"), ("Mini-ITX", "Mini-ITX")]
MB_CHIPSET_CHOICES = [
    ("", "—"),
    ("H61", "H61"), ("H81", "H81"), ("H410", "H410"), ("H510", "H510"),
    ("H610", "H610"), ("B760", "B760"), ("Z790", "Z790"),
    ("A620", "A620"), ("B550", "B550"), ("B650", "B650"), ("B650E", "B650E"),
    ("X670", "X670"), ("B840", "B840"), ("B850", "B850"),
    ("X870", "X870"), ("X870E", "X870E"), ("B860", "B860"), ("Z890", "Z890"),
]
MB_RAM_SLOT_CHOICES = [(0, "—"), (2, "2 ta"), (4, "4 ta")]
MB_SATA_CHOICES = [(0, "—"), (2, "2"), (4, "4")]
SSD_INTERFACE_CHOICES = [("NVMe", "NVMe"), ("SATA", "SATA")]
SSD_FORM_CHOICES = [('M.2', 'M.2'), ('2.5"', '2.5"')]
SSD_PCIE_CHOICES = [("", "—"), ("Gen3", "Gen3"), ("Gen4", "Gen4"), ("Gen5", "Gen5")]
HDD_FORM_CHOICES = [('3.5"', '3.5"'), ('2.5"', '2.5"')]
EFFICIENCY_CHOICES = [("None", "No certification"), ("80+ Bronze", "80+ Bronze"),
                      ("80+ Gold", "80+ Gold"), ("80+ Platinum", "80+ Platinum")]
COOLER_CHOICES = [("Air", "Havo"), ("Liquid", "Suvli")]
AIO_CHIPSET_CHOICES = [("H61", "H61"), ("H81", "H81"), ("H410", "H410"),
                       ("H510", "H510"), ("H610", "H610")]
AIO_SIZE_CHOICES = [('24"', '24"'), ('27"', '27"'), ('32"', '32"')]
AIO_PANEL_CHOICES = [("IPS", "IPS"), ("VA", "VA"), ("TN", "TN"), ("LED", "LED"), ("OLED", "OLED")]
AIO_COLOR_CHOICES = [("white", "White"), ("black", "Black")]
AIO_SOCKET_BY_CHIPSET = {
    "H61": "LGA1155",
    "H81": "LGA1150",
    "H410": "LGA1200",
    "H510": "LGA1200",
    "H610": "LGA1700",
}
AIO_SCREEN_TYPE_CHOICES = [("flat", "Flat"), ("curved", "Curved")]
AIO_RESOLUTION_CHOICES = [
    ("1366x768", "HD (1366x768)"),
    ("1920x1080", "Full HD (1920x1080)"),
    ("2560x1440", "QHD (2560x1440)"),
    ("3840x2160", "4K UHD (3840x2160)"),
]
AIO_SLOT_CHOICES = [(0, "0"), (1, "1"), (2, "2")]
CASE_TYPE_CHOICES = [("Mini", "Mini-tower"), ("Mid", "Mid-tower"), ("Full", "Full-tower")]
PANEL_CHOICES = [("IPS", "IPS"), ("VA", "VA"), ("TN", "TN"), ("LED", "LED"), ("OLED", "OLED")]
CONNECTION_CHOICES = [("Wired", "Simli"), ("Wireless", "Simsiz")]
KBM_CONNECTION_CHOICES = [("Wired", "Wired"), ("Wireless", "Wireless")]
KBM_LAYOUT_CHOICES = [("EN", "EN"), ("RU", "RU"), ("EN-RU", "EN-RU")]
KBM_LIGHTING_CHOICES = [("none", "None"), ("single", "Single Color"), ("rgb", "RGB")]
KBM_SWITCH_CHOICES = [
    ("membrane", "Membrane"),
    ("scissor", "Scissor"),
    ("semi-mechanical", "Semi-mechanical"),
    ("mechanical", "Mechanical"),
]
KBM_COLOR_CHOICES = [("white", "White"), ("black", "Black"), ("gray", "Gray")]
COOLER_RADIATOR_CHOICES = [(0, "—"), (120, "120 mm"), (240, "240 mm"),
                            (280, "280 mm"), (360, "360 mm")]
COOLER_FAN_CHOICES = [(0, "—"), (80, "80 mm"), (92, "92 mm"),
                      (120, "120 mm"), (140, "140 mm")]
GPU_VRAM_TYPE_CHOICES = [("", "—"), ("GDDR5", "GDDR5"), ("GDDR6", "GDDR6"),
                         ("GDDR6X", "GDDR6X"), ("HBM", "HBM")]
GPU_BUS_CHOICES = [(0, "—"), (64, "64 bit"), (128, "128 bit"), (192, "192 bit"),
                   (256, "256 bit"), (320, "320 bit"), (384, "384 bit")]
GPU_WIDTH_CHOICES = [(0, "—"), (1, "1 slot"), (2, "2 slot"), (3, "3 slot")]
HDD_INTERFACE_CHOICES = [("", "—"), ("SATA", "SATA III"), ("SAS", "SAS"), ("USB", "USB")]
PSU_FORM_CHOICES = [("", "—"), ("ATX", "ATX"), ("SFX", "SFX"), ("SFX-L", "SFX-L")]
PSU_VERSION_CHOICES = [("", "—"), ("ATX 2.4", "ATX 2.4"), ("ATX 3.0", "ATX 3.0"),
                       ("ATX 3.1", "ATX 3.1")]
CASE_PANEL_CHOICES = [("", "—"), ("Glass", "Shisha"), ("Mesh", "Mesh"), ("Solid", "Metall")]
CASE_COLOR_CHOICES = [("", "—"), ("black", "Black"), ("white", "White")]
MONITOR_RESOLUTION_CHOICES = [
    ("", "—"), ("1366x768", "HD (1366x768)"), ("1920x1080", "Full HD (1920x1080)"),
    ("2560x1440", "QHD (2560x1440)"), ("3840x2160", "4K UHD (3840x2160)"),
]
HEADSET_TYPE_CHOICES = [("", "—"), ("Over-ear", "Over-ear"), ("On-ear", "On-ear"),
                        ("In-ear", "In-ear")]
PRINTER_TYPE_CHOICES = [("Laser", "Laser"), ("Inkjet", "Siyohli"), ("LED", "LED")]
PAPER_SIZE_CHOICES = [("A4", "A4"), ("A3", "A3"), ("A4+A3", "A4 + A3")]


GENERIC_BRANDS = {"", "—", "-", "none", "no name", "n/a", "generic", "stock", "oem"}


class Component(models.Model):
    """Barcha qismlar uchun umumiy asos."""
    name = models.CharField("Nomi", max_length=200)
    price = models.DecimalField("Narxi (USD)", max_digits=10, decimal_places=2, default=0)
    brand = models.CharField("Brend", max_length=30, blank=True, default="")

    class Meta:
        abstract = True
        ordering = ["id"]

    def __str__(self):
        return self.name

    @property
    def display_name(self):
        """Kartochkalar uchun nom: "Brend Model", brend yo'q bo'lsa faqat model.

        Nom allaqachon brendni o'z ichiga olsa, takrorlanmaydi.
        """
        name = (self.name or "").strip()
        brand = (self.brand or "").strip()
        if not name:
            return brand
        if brand.lower() in GENERIC_BRANDS:
            return name
        if brand.lower() in name.lower():
            return name
        return f"{brand} {name}"


class CPU(Component):
    socket = models.CharField("Soket", max_length=20, choices=SOCKET_CHOICES, blank=True)
    cores = models.PositiveIntegerField("Total Cores", default=0)
    threads = models.PositiveIntegerField("Total Threads", default=0)
    max_turbo_ghz = models.DecimalField("Max Turbo Frequency (GHz)", max_digits=4,
                                        decimal_places=2, null=True, blank=True)
    cache = models.CharField("Cache", max_length=60, blank=True, default="")
    base_power_w = models.PositiveIntegerField("Processor Base Power (W)", default=0)
    max_turbo_power_w = models.PositiveIntegerField("Maximum Turbo Power (W)", null=True, blank=True)
    memory_types = models.CharField("Memory Types", max_length=120, choices=CPU_MEMORY_TYPE_CHOICES,
                                     blank=True, default="")
    memory_speed = models.CharField("Memory Speed", max_length=60, blank=True, default="")
    gpu_name = models.CharField("GPU Name", max_length=120, choices=CPU_GPU_CHOICES,
                                blank=True, default="")
    watt = models.PositiveIntegerField("Quvvat (W, eskisa)", default=0)

    class Meta(Component.Meta):
        verbose_name = "CPUs"
        verbose_name_plural = "CPUs"
        db_table = "builder_cpu"


class Motherboard(Component):
    chipset = models.CharField("Chipset", max_length=10, choices=MB_CHIPSET_CHOICES,
                               blank=True, default="")
    socket = models.CharField("Soket", max_length=20, choices=SOCKET_CHOICES, blank=True)
    ram_type = models.CharField("RAM turi", max_length=10, choices=RAM_CHOICES, blank=True)
    ram_slots = models.PositiveSmallIntegerField("RAM slotlari",
                                                 choices=MB_RAM_SLOT_CHOICES, default=2)
    max_ram_gb = models.PositiveIntegerField("Maks. RAM (GB)", default=64)
    max_ram_mhz = models.PositiveIntegerField("Maks. RAM tezligi (MHz)", default=0)
    form_factor = models.CharField("Form-faktor", max_length=20, choices=MB_FORM_CHOICES, blank=True)
    m2_slots = models.PositiveIntegerField("M.2 slotlari", default=1)
    sata_ports = models.PositiveSmallIntegerField("SATA portlari",
                                                  choices=MB_SATA_CHOICES, default=4)
    pcie_gen = models.CharField("PCIe avlodi", max_length=5, choices=SSD_PCIE_CHOICES,
                                blank=True, default="")
    wifi = models.BooleanField("WiFi", default=False)
    bluetooth = models.BooleanField("Bluetooth", default=False)
    rgb = models.BooleanField("RGB", default=False)

    class Meta(Component.Meta):
        verbose_name = "MBs"
        verbose_name_plural = "MBs"
        db_table = "builder_motherboard"


class RAM(Component):
    ram_type = models.CharField("RAM turi", max_length=10, choices=RAM_CHOICES, blank=True)
    capacity_gb = models.PositiveIntegerField("Umumiy hajmi (GB)", default=0)
    speed_mhz = models.PositiveIntegerField("Tezligi (MHz)", default=0)
    modules = models.PositiveSmallIntegerField("Modullar soni", choices=RAM_MODULE_CHOICES, default=1)
    form_factor = models.CharField("Form-faktor", max_length=8, choices=RAM_FORM_CHOICES, default="DIMM")
    cl = models.PositiveSmallIntegerField("CL (kechikish)", null=True, blank=True)
    radiator = models.BooleanField("Radiator", default=False)
    long_dimm = models.BooleanField("Long DIMM", default=False)
    rgb = models.BooleanField("RGB", default=False)
    note = models.CharField("Izoh", max_length=80, blank=True, default="")

    def build_name(self):
        """Nom xususiyatlardan yig'iladi: brend + hajm + tur + tezlik + ..."""
        per = self.capacity_gb // self.modules if self.modules and self.capacity_gb else self.capacity_gb
        kit = str(per) + 'x' + str(self.modules) if self.modules == 2 and per else ""
        parts = [
            self.brand,
            str(self.capacity_gb) + 'GB' if self.capacity_gb else "",
            self.ram_type,
            str(self.speed_mhz) + 'MHz' if self.speed_mhz else "",
            kit,
            'SO-DIMM' if self.form_factor == 'SO-DIMM' else "",
            'CL' + str(self.cl) if self.cl else "",
            'Radiator' if self.radiator else "",
            'LongDIMM' if self.long_dimm else "",
            'RGB' if self.rgb else "",
            self.note,
        ]
        return " ".join(p for p in parts if p).strip()[:200] or "RAM"

    def save(self, *args, **kwargs):
        # Model nomi qo'lda o'zgartiriladi; faqat bo'sh bo'lsa xususiyatlardan yig'iladi.
        auto_named = not (self.name or "").strip()
        if auto_named:
            self.name = self.build_name()
        update_fields = kwargs.get("update_fields")
        if update_fields is not None and auto_named:
            kwargs["update_fields"] = list(set(update_fields) | {"name"})
        super().save(*args, **kwargs)

    class Meta(Component.Meta):
        verbose_name = "RAMs"
        verbose_name_plural = "RAMs"
        db_table = "builder_ram"


class Cooler(Component):
    cooler_type = models.CharField("Turi", max_length=10, choices=COOLER_CHOICES, default="Air")
    sockets = models.CharField("Qo'llab-quvvatlagan soketlar", max_length=100,
                               help_text="Vergul bilan: LGA1700,AM4,AM5", default="")
    cooling_watt = models.PositiveIntegerField("Sovutish quvvati (W)", default=0)
    height_mm = models.PositiveIntegerField("Balandligi (mm)", default=0)
    radiator_mm = models.PositiveSmallIntegerField("Radiator o'lchami",
                                                   choices=COOLER_RADIATOR_CHOICES, default=0)
    fan_mm = models.PositiveSmallIntegerField("Ventilyator o'lchami",
                                              choices=COOLER_FAN_CHOICES, default=0)
    noise_db = models.PositiveSmallIntegerField("Shovqin (dB)", default=0)
    rgb = models.BooleanField("RGB", default=False)

    class Meta(Component.Meta):
        verbose_name = "COOLERs"
        verbose_name_plural = "COOLERs"
        db_table = "builder_cooler"


class AIO(Component):
    """All-in-one (AIO) kompyuterlar."""
    screen_size = models.CharField("Ekran o'lchami", max_length=5, choices=AIO_SIZE_CHOICES, default='24"')
    resolution = models.CharField("Ekran razmeri", max_length=12,
                                  choices=AIO_RESOLUTION_CHOICES, default="1920x1080")
    screen_type = models.CharField("Ekran turi", max_length=10,
                                   choices=AIO_SCREEN_TYPE_CHOICES, default="flat")
    panel = models.CharField("Matritsa", max_length=5, choices=AIO_PANEL_CHOICES, default="IPS")
    chipset = models.CharField("Chipset", max_length=10, choices=AIO_CHIPSET_CHOICES, default="H61")
    webcam = models.BooleanField("Veb-kamera", default=True)
    wifi = models.BooleanField("WiFi", default=True)
    bluetooth = models.BooleanField("Bluetooth", default=True)
    m2_nvme = models.BooleanField("M.2 NVMe (eskisa)", default=False)
    m2_slots = models.PositiveIntegerField("NVME M.2 Slot soni",
                                           choices=AIO_SLOT_CHOICES, default=1)
    hdd_ports = models.PositiveIntegerField("HDD port soni",
                                            choices=AIO_SLOT_CHOICES, default=1)
    ram_type = models.CharField("RAM turi", max_length=10, choices=RAM_CHOICES, default="DDR3")
    ddr5 = models.BooleanField("DDR5 (eskisa)", default=False)
    color = models.CharField("Color", max_length=20, choices=AIO_COLOR_CHOICES, default="white")
    model_code = models.CharField("Model kodi", max_length=30, blank=True, default="")
    note = models.CharField("Izoh", max_length=100, blank=True, default="")

    @property
    def cpu_socket(self):
        """CPU soketi chipsetdan avtomatik aniqlanadi (yagona manba — chipset)."""
        return AIO_SOCKET_BY_CHIPSET.get(self.chipset, "")

    def build_name(self):
        """Qisqa nom: brend, ekran, chipset, RAM va rang (qolgani kartochkada pastda)."""
        panel = self.panel if self.panel and self.panel != "—" else ""
        parts = [
            self.brand,
            self.screen_size,
            panel,
            self.get_screen_type_display() if self.screen_type else "",
            self.chipset,
            self.ram_type,
            self.get_color_display() if self.color else "",
        ]
        return " ".join(p for p in parts if p).strip()[:200] or "AIO"

    def save(self, *args, **kwargs):
        # Model nomi qo'lda o'zgartiriladi; faqat bo'sh bo'lsa xususiyatlardan yig'iladi.
        auto_named = not (self.name or "").strip()
        if auto_named:
            self.name = self.build_name()
        update_fields = kwargs.get("update_fields")
        if update_fields is not None and auto_named:
            kwargs["update_fields"] = list(set(update_fields) | {"name"})
        super().save(*args, **kwargs)

    class Meta(Component.Meta):
        verbose_name = "AIOs"
        verbose_name_plural = "AIOs"
        db_table = "builder_aio"


class GPU(Component):
    chipset = models.CharField("Chipset", max_length=20, default="NVIDIA")
    vram_gb = models.PositiveIntegerField("Videoxotira (GB)", default=0)
    vram_type = models.CharField("VRAM turi", max_length=10,
                                 choices=GPU_VRAM_TYPE_CHOICES, blank=True, default="")
    memory_bus = models.PositiveSmallIntegerField("Xotira shini",
                                                  choices=GPU_BUS_CHOICES, default=0)
    pcie_gen = models.CharField("PCIe avlodi", max_length=5, choices=SSD_PCIE_CHOICES,
                                blank=True, default="")
    watt = models.PositiveIntegerField("Quvvat (W)", default=0)
    recommended_psu_w = models.PositiveIntegerField("Tavsiya etilgan PSU (W)", default=0)
    length_mm = models.PositiveIntegerField("Uzunligi (mm)", default=0)
    width_slots = models.PositiveSmallIntegerField("Qalinligi (slot)",
                                                   choices=GPU_WIDTH_CHOICES, default=0)
    rgb = models.BooleanField("RGB", default=False)

    class Meta(Component.Meta):
        verbose_name = "GPUs"
        verbose_name_plural = "GPUs"
        db_table = "builder_gpu"


class SSD(Component):
    interface = models.CharField("Interfeys", max_length=10,
                                 choices=SSD_INTERFACE_CHOICES, default="NVMe")
    capacity_gb = models.PositiveIntegerField("Hajmi (GB)", default=0)
    form_factor = models.CharField("Form-faktor", max_length=8, choices=SSD_FORM_CHOICES, default="M.2")
    speed_mbs = models.PositiveIntegerField("Tezligi (MB/s)", default=0)
    pcie_gen = models.CharField("PCIe avlodi", max_length=5, choices=SSD_PCIE_CHOICES,
                                blank=True, default="")
    model = models.CharField("Model", max_length=60, blank=True, default="")

    def build_name(self):
        """Nom xususiyatlardan yig'iladi (RAM/AIO kabi)."""
        cap = self.capacity_gb
        size = (str(cap // 1000) + 'TB') if cap and cap % 1000 == 0 and cap >= 1000 else (
            str(cap) + 'GB' if cap else "")
        form = dict(SSD_FORM_CHOICES).get(self.form_factor, self.form_factor)
        parts = [
            self.brand,
            self.model,
            size,
            self.interface,
            form,
        ]
        return " ".join(p for p in parts if p).strip()[:200] or "SSD"

    def save(self, *args, **kwargs):
        # Model nomi qo'lda o'zgartiriladi; faqat bo'sh bo'lsa xususiyatlardan yig'iladi.
        auto_named = not (self.name or "").strip()
        if auto_named:
            self.name = self.build_name()
        update_fields = kwargs.get("update_fields")
        if update_fields is not None and auto_named:
            kwargs["update_fields"] = list(set(update_fields) | {"name"})
        super().save(*args, **kwargs)

    class Meta(Component.Meta):
        verbose_name = "SSDs"
        verbose_name_plural = "SSDs"
        db_table = "builder_ssd"


class HDD(Component):
    form_factor = models.CharField("Form-faktor", max_length=10, choices=HDD_FORM_CHOICES, default='3.5"')
    capacity_gb = models.PositiveIntegerField("Hajmi (GB)", default=0)
    rpm = models.PositiveIntegerField("Aylanish tezligi (rpm)", default=0)
    interface = models.CharField("Interfeys", max_length=10,
                                 choices=HDD_INTERFACE_CHOICES, blank=True, default="")
    cache_mb = models.PositiveIntegerField("Kesh (MB)", default=0)
    speed_mbs = models.PositiveIntegerField("Tezligi (MB/s)", default=0)

    class Meta(Component.Meta):
        verbose_name = "HDDs"
        verbose_name_plural = "HDDs"
        db_table = "builder_hdd"


class PSU(Component):
    watt = models.PositiveIntegerField("Quvvat (W)", default=0)
    efficiency = models.CharField("Sertifikat", max_length=20, choices=EFFICIENCY_CHOICES, default="None")
    modular = models.BooleanField("Modulli", default=False)
    form_factor = models.CharField("Form-faktor", max_length=10,
                                   choices=PSU_FORM_CHOICES, blank=True, default="")
    atx_version = models.CharField("ATX versiyasi", max_length=10,
                                   choices=PSU_VERSION_CHOICES, blank=True, default="")
    pcie5 = models.BooleanField("PCIe 5 (12VHPWR)", default=False)
    fan_mm = models.PositiveSmallIntegerField("Ventilyator o'lchami",
                                              choices=COOLER_FAN_CHOICES, default=0)
    connectors_8pin = models.PositiveSmallIntegerField("8-pin ulagichlar", default=0)

    class Meta(Component.Meta):
        verbose_name = "PSUs"
        verbose_name_plural = "PSUs"
        db_table = "builder_psu"


class Case(Component):
    case_type = models.CharField("Korpus turi", max_length=10, choices=CASE_TYPE_CHOICES, default="Mid")
    form_factors = models.CharField("Mos platalar", max_length=100,
                                    help_text="Vergul bilan: ATX,Micro-ATX,Mini-ITX", default="ATX")
    max_gpu_length = models.PositiveIntegerField("Maks. GPU uzunligi (mm)", default=0)
    max_cooler_height = models.PositiveIntegerField("Maks. sovutgich balandligi (mm)", default=0)
    max_radiator_mm = models.PositiveSmallIntegerField("Maks. radiator",
                                                       choices=COOLER_RADIATOR_CHOICES, default=0)
    max_psu_length_mm = models.PositiveIntegerField("Maks. PSU uzunligi (mm)", default=0)
    fan_slots = models.PositiveSmallIntegerField("Ventilyator uyalari", default=0)
    side_panel = models.CharField("Yon panel", max_length=10,
                                  choices=CASE_PANEL_CHOICES, blank=True, default="")
    color = models.CharField("Rangi", max_length=10, choices=CASE_COLOR_CHOICES,
                             blank=True, default="")
    usb_c = models.BooleanField("USB-C", default=False)

    class Meta(Component.Meta):
        verbose_name = "CASEs"
        verbose_name_plural = "CASEs"
        db_table = "builder_case"


class Monitor(Component):
    panel = models.CharField("Matritsa", max_length=10, choices=PANEL_CHOICES, blank=True)
    size_inch = models.PositiveIntegerField("Diagonali (dyuym)", default=0)
    refresh_hz = models.PositiveIntegerField("Yangilanish (Hz)", default=0)
    resolution = models.CharField("Razmeri", max_length=12,
                                  choices=MONITOR_RESOLUTION_CHOICES, blank=True, default="")
    response_ms = models.PositiveSmallIntegerField("Javob vaqti (ms)", default=0)
    brightness_nits = models.PositiveIntegerField("Yorqinlik (nit)", default=0)
    curved = models.BooleanField("Egri ekran", default=False)
    hdr = models.BooleanField("HDR", default=False)

    class Meta(Component.Meta):
        verbose_name = "MONITORs"
        verbose_name_plural = "MONITORs"
        db_table = "builder_monitor"


class Printer(Component):
    printer_type = models.CharField("Turi", max_length=10, choices=PRINTER_TYPE_CHOICES, default="Laser")
    connection = models.CharField("Ulanish", max_length=10, choices=CONNECTION_CHOICES, default="Wired")
    paper_size = models.CharField("Qog'oz o'lchami", max_length=10, choices=PAPER_SIZE_CHOICES, default="A4")
    color_print = models.BooleanField("Rangli chop etish", default=True)
    duplex = models.BooleanField("Ikki tomonlama", default=False)
    speed_ppm = models.PositiveIntegerField("Tezligi (ppm)", default=0)
    resolution_dpi = models.PositiveIntegerField("Chop etish razmeri (dpi)", default=0)
    paper_tray_sheets = models.PositiveIntegerField("Qog'oz qutisi (varaq)", default=0)
    scan = models.BooleanField("Skanner", default=False)
    adf = models.BooleanField("Avtomatik hujjat beruvchi", default=False)

    class Meta(Component.Meta):
        verbose_name = "PRINTERs"
        verbose_name_plural = "PRINTERs"
        db_table = "builder_printer"


class KeyboardMouse(Component):
    # legacy fields kept for DB compatibility
    model_code = models.CharField("Model", max_length=60, blank=True, default="")
    bundle_type = models.CharField("Turi/To'plam", max_length=20, blank=True, default="combo")

    connection = models.CharField("Ulanish", max_length=10, choices=KBM_CONNECTION_CHOICES, default="Wired")
    layout = models.CharField("Layout", max_length=10, choices=KBM_LAYOUT_CHOICES, default="EN-RU")
    lighting = models.CharField("Yoritish", max_length=15, choices=KBM_LIGHTING_CHOICES, default="none")
    switch_type = models.CharField("Switch turi", max_length=20, choices=KBM_SWITCH_CHOICES, default="membrane")
    color = models.CharField("Rangi", max_length=20, choices=KBM_COLOR_CHOICES, blank=True, default="")

    def build_name(self):
        parts = [
            (self.brand or "").strip(),
            (self.model_code or "").strip(),
            self.get_connection_display(),
            self.get_color_display(),
        ]
        out = []
        for p in parts:
            if p and p not in out:
                out.append(p)
        return " ".join(out).strip()[:200] or "KB&Ms"

    def save(self, *args, **kwargs):
        # Model nomi qo'lda o'zgartiriladi; faqat bo'sh bo'lsa xususiyatlardan yig'iladi.
        auto_named = not (self.name or "").strip()
        if auto_named:
            self.name = self.build_name()
        update_fields = kwargs.get("update_fields")
        if update_fields is not None and auto_named:
            kwargs["update_fields"] = list(set(update_fields) | {"name"})
        super().save(*args, **kwargs)

    class Meta(Component.Meta):
        verbose_name = "KB&Ms"
        verbose_name_plural = "KB&Ms"
        db_table = "builder_keyboardmouse"


class Headset(Component):
    """Quloqchin / headset — ixtiyoriy aksessuar."""
    connection = models.CharField("Ulanish", max_length=10, choices=CONNECTION_CHOICES, default="Wired")
    surround = models.BooleanField("Ovoz atrofida (surround)", default=False)
    headset_type = models.CharField("Turi", max_length=10,
                                    choices=HEADSET_TYPE_CHOICES, blank=True, default="")
    mic = models.BooleanField("Mikrofon", default=True)
    battery_hours = models.PositiveSmallIntegerField("Batareya (soat)", default=0)
    noise_cancelling = models.BooleanField("Shovqinni bostirish", default=False)
    rgb = models.BooleanField("RGB", default=False)

    class Meta(Component.Meta):
        verbose_name = "HEADSETs"
        verbose_name_plural = "HEADSETs"
        db_table = "builder_headset"

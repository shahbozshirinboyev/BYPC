import json

from django.contrib import admin
from django.utils.html import format_html

from bypc.admin_site import admin_site
from .models import (
    CPU, Motherboard, RAM, Cooler, AIO, GPU, SSD, HDD, PSU, Case,
    Monitor, Printer, KeyboardMouse, Headset, AIO_SOCKET_BY_CHIPSET,
)


class BaseAdmin(admin.ModelAdmin):
    search_fields = ("name", "brand")
    list_display = ("name", "brand", "price")
    list_per_page = 200
    list_max_show_all = 1000

    class Media:
        css = {"all": ("products/css/admin_form.css",)}

    def formfield_for_dbfield(self, db_field, request, **kwargs):
        if db_field.name == "name":
            kwargs["label"] = "Model"
        return super().formfield_for_dbfield(db_field, request, **kwargs)


@admin.register(CPU, site=admin_site)
class CPUAdmin(BaseAdmin):
    list_display = ("name_display", "socket", "cores", "threads", "max_turbo_ghz",
                    "base_power_w", "max_turbo_power_w", "price")
    list_filter = ("socket", "cores", "threads")
    search_fields = ("name",)
    exclude = ("watt",)
    fieldsets = (
        ("Asosiy", {"fields": ("brand", "name", "price")}),
        ("CPU", {"fields": ("socket", "cores", "threads", "max_turbo_ghz", "cache",
                            "base_power_w", "max_turbo_power_w")}),
        ("Platforma", {"fields": ("memory_types", "memory_speed", "gpu_name")}),
    )

    @admin.display(description="Model", ordering="name")
    def name_display(self, obj):
        return obj.name


@admin.register(Motherboard, site=admin_site)
class MotherboardAdmin(BaseAdmin):
    # Nom qo'lda kiritiladi: import qilingan yozuvlar nomi o'zgarib ketmasligi uchun.
    list_display = ("name", "brand", "chipset", "socket", "ram_type",
                    "ram_slots", "max_ram_gb", "form_factor", "m2_slots",
                    "sata_ports", "price")
    list_filter = ("brand", "chipset", "socket", "ram_type", "ram_slots",
                   "form_factor", "m2_slots", "sata_ports", "pcie_gen",
                   "wifi", "bluetooth", "rgb")
    fieldsets = (
        ("Asosiy", {"fields": ("brand", "name", "price")}),
        ("Platforma", {"fields": ("chipset", "socket", "ram_type", "ram_slots",
                                  "max_ram_gb", "max_ram_mhz")}),
        ("Slotlar", {"fields": ("form_factor", "m2_slots", "sata_ports", "pcie_gen")}),
        ("Qo'shimcha", {"fields": ("wifi", "bluetooth", "rgb")}),
    )


@admin.register(RAM, site=admin_site)
class RAMAdmin(BaseAdmin):
    # Nom xususiyatlardan avtomatik yig'iladi (AIO kabi).
    # CL, Long DIMM va Izoh formada ko'rsatilmaydi.
    exclude = ("cl", "long_dimm", "note")
    list_display = ("name_display", "brand", "ram_type", "capacity_gb", "speed_mhz",
                    "modules", "form_factor", "price")
    list_filter = ("brand", "ram_type", "capacity_gb", "speed_mhz", "modules",
                   "form_factor", "rgb", "radiator")
    fieldsets = (
        ("Asosiy", {"fields": ("brand", "name", "price")}),
        ("Xususiyatlar", {"fields": ("capacity_gb", "modules", "speed_mhz", "form_factor")}),
        ("Tashqi ko‘rinish", {"fields": ("radiator", "rgb")}),
    )

    @admin.display(description="Model", ordering="name")
    def name_display(self, obj):
        return obj.name


@admin.register(Cooler, site=admin_site)
class CoolerAdmin(BaseAdmin):
    list_display = ("name", "brand", "cooler_type", "cooling_watt", "height_mm",
                    "radiator_mm", "fan_mm", "price")
    list_filter = ("brand", "cooler_type", "cooling_watt", "radiator_mm", "fan_mm", "rgb")
    fieldsets = (
        ("Asosiy", {"fields": ("brand", "name", "price")}),
        ("Sovutish", {"fields": ("cooler_type", "cooling_watt", "sockets")}),
        ("O'lcham", {"fields": ("height_mm", "radiator_mm", "fan_mm", "noise_db")}),
        ("Qo'shimcha", {"fields": ("rgb",)}),
    )


@admin.register(AIO, site=admin_site)
class AIOAdmin(BaseAdmin):
    list_display = ("name", "brand", "screen_size", "resolution", "panel", "screen_type",
                    "chipset", "ram_type", "m2_slots", "hdd_ports", "price")
    list_filter = ("brand", "screen_size", "resolution", "panel", "screen_type",
                   "chipset", "ram_type", "m2_slots", "hdd_ports")
    # Nom avtomatik yig'iladi; eski (eskisa) va kiritilmaydigan maydonlar formada ko'rsatilmaydi.
    exclude = ("m2_nvme", "ddr5", "model_code", "note")
    readonly_fields = ("socket_display",)
    fieldsets = (
        ("Asosiy", {"fields": ("brand", "name", "price")}),
        ("Ekran", {"fields": ("screen_size", "resolution", "panel", "screen_type")}),
        ("Platforma", {"fields": ("chipset", "socket_display", "ram_type", "m2_slots", "hdd_ports")}),
        ("Qo'shimcha", {"fields": ("wifi", "bluetooth", "webcam")}),
    )

    @admin.display(description="CPU socket")
    def socket_display(self, obj):
        """Socket chipsetga qarab avtomatik ko'rsatiladi (tanlanishi bilan jonli yangilanadi)."""
        socket = (obj.cpu_socket if obj else "") or "—"
        return format_html(
            '<span class="aio-socket" data-map="{}">{}</span>',
            json.dumps(AIO_SOCKET_BY_CHIPSET),
            socket,
        )

    class Media:
        js = ("products/js/aio_socket.js",)


@admin.register(GPU, site=admin_site)
class GPUAdmin(BaseAdmin):
    list_display = ("name", "brand", "chipset", "vram_gb", "vram_type", "memory_bus",
                    "watt", "length_mm", "price")
    list_filter = ("brand", "chipset", "vram_gb", "vram_type", "memory_bus", "pcie_gen", "rgb")
    fieldsets = (
        ("Asosiy", {"fields": ("brand", "name", "price")}),
        ("Videokarta", {"fields": ("chipset", "vram_gb", "vram_type", "memory_bus", "pcie_gen")}),
        ("Quvvat va o'lcham", {"fields": ("watt", "recommended_psu_w", "length_mm", "width_slots")}),
        ("Qo'shimcha", {"fields": ("rgb",)}),
    )


@admin.register(SSD, site=admin_site)
class SSDAdmin(BaseAdmin):
    # Nom xususiyatlardan avtomatik yig'iladi (RAM/AIO kabi).
    exclude = ("model",)
    list_display = ("name_display", "brand", "interface", "capacity_gb", "form_factor",
                    "speed_mbs", "pcie_gen", "price")
    list_filter = ("brand", "interface", "capacity_gb", "form_factor", "pcie_gen")
    fieldsets = (
        ("Asosiy", {"fields": ("brand", "name", "price")}),
        ("Xususiyatlar", {"fields": ("capacity_gb", "interface", "form_factor",
                                     "speed_mbs", "pcie_gen")}),
    )

    @admin.display(description="Model", ordering="name")
    def name_display(self, obj):
        return obj.name


@admin.register(HDD, site=admin_site)
class HDDAdmin(BaseAdmin):
    list_display = ("name", "brand", "form_factor", "capacity_gb", "rpm",
                    "interface", "cache_mb", "price")
    list_filter = ("brand", "form_factor", "capacity_gb", "rpm", "interface")
    fieldsets = (
        ("Asosiy", {"fields": ("brand", "name", "price")}),
        ("Disk", {"fields": ("form_factor", "capacity_gb", "rpm", "interface",
                             "cache_mb", "speed_mbs")}),
    )


@admin.register(PSU, site=admin_site)
class PSUAdmin(BaseAdmin):
    list_display = ("name", "brand", "watt", "efficiency", "modular",
                    "form_factor", "atx_version", "price")
    list_filter = ("brand", "efficiency", "watt", "modular", "form_factor",
                   "atx_version", "pcie5")
    fieldsets = (
        ("Asosiy", {"fields": ("brand", "name", "price")}),
        ("Quvvat", {"fields": ("watt", "efficiency", "modular")}),
        ("Standart", {"fields": ("form_factor", "atx_version", "pcie5")}),
        ("Ulagichlar", {"fields": ("fan_mm", "connectors_8pin")}),
    )


@admin.register(Case, site=admin_site)
class CaseAdmin(BaseAdmin):
    list_display = ("name", "brand", "case_type", "form_factors", "max_gpu_length",
                    "max_cooler_height", "max_radiator_mm", "price")
    list_filter = ("brand", "case_type", "form_factors", "max_radiator_mm",
                   "side_panel", "color", "usb_c")
    fieldsets = (
        ("Asosiy", {"fields": ("brand", "name", "price")}),
        ("Korpus", {"fields": ("case_type", "form_factors", "side_panel", "color")}),
        ("Cheklovlar", {"fields": ("max_gpu_length", "max_cooler_height",
                                   "max_radiator_mm", "max_psu_length_mm")}),
        ("Qo'shimcha", {"fields": ("fan_slots", "usb_c")}),
    )


@admin.register(Monitor, site=admin_site)
class MonitorAdmin(BaseAdmin):
    list_display = ("name", "brand", "panel", "size_inch", "resolution",
                    "refresh_hz", "price")
    list_filter = ("brand", "panel", "size_inch", "resolution", "refresh_hz",
                   "curved", "hdr")
    fieldsets = (
        ("Asosiy", {"fields": ("brand", "name", "price")}),
        ("Ekran", {"fields": ("size_inch", "panel", "resolution", "refresh_hz",
                              "response_ms", "brightness_nits")}),
        ("Qo'shimcha", {"fields": ("curved", "hdr")}),
    )


@admin.register(KeyboardMouse, site=admin_site)
class KeyboardMouseAdmin(BaseAdmin):
    list_display = ("name", "brand", "connection", "layout", "lighting", "switch_type", "color", "price")
    list_filter = ("brand", "connection", "layout", "lighting", "switch_type", "color")
    exclude = ("model_code", "bundle_type")
    fieldsets = (
        ("Asosiy", {"fields": ("brand", "name", "price")}),
        ("Xususiyatlar", {"fields": ("connection", "layout", "lighting", "switch_type", "color")}),
    )


@admin.register(Headset, site=admin_site)
class HeadsetAdmin(BaseAdmin):
    list_display = ("name", "brand", "connection", "headset_type", "surround",
                    "mic", "price")
    list_filter = ("brand", "connection", "headset_type", "surround", "mic",
                   "noise_cancelling", "rgb")
    fieldsets = (
        ("Asosiy", {"fields": ("brand", "name", "price")}),
        ("Quloqchin", {"fields": ("headset_type", "connection", "surround", "mic")}),
        ("Qo'shimcha", {"fields": ("battery_hours", "noise_cancelling", "rgb")}),
    )


@admin.register(Printer, site=admin_site)
class PrinterAdmin(BaseAdmin):
    list_display = ("name", "brand", "printer_type", "connection", "paper_size",
                    "resolution_dpi", "scan", "price")
    list_filter = ("brand", "printer_type", "connection", "paper_size", "color_print",
                   "duplex", "scan", "adf")
    fieldsets = (
        ("Asosiy", {"fields": ("brand", "name", "price")}),
        ("Printer", {"fields": ("printer_type", "connection", "paper_size",
                                "color_print", "duplex", "speed_ppm")}),
        ("Chop etish", {"fields": ("resolution_dpi", "paper_tray_sheets")}),
        ("Qo'shimcha", {"fields": ("scan", "adf")}),
    )

from django.contrib import admin
from .models import PrinterStatus, Document, Printer

# Register your models here.
admin.site.register(Document)
admin.site.register(Printer)
admin.site.register(PrinterStatus)
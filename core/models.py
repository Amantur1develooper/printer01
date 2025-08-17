from django.db import models
from PyPDF2 import PdfReader


import os
from PyPDF2 import PdfReader
from docx import Document as DocxDocument
from pptx import Presentation
from django.core.exceptions import ValidationError
from docx import Document
class Printer(models.Model):
    name = models.CharField(max_length=255, verbose_name="Название устройства")
    paper_count = models.PositiveIntegerField(default=0, verbose_name="Остаток бумаги (в листах)")

import subprocess
from PyPDF2 import PdfReader
import subprocess
from docx2python import docx2python

import os
from PyPDF2 import PdfReader
from docx import Document as DocxDocument
from pptx import Presentation
from django.core.exceptions import ValidationError
from PyPDF2.errors import PdfReadError

class Document(models.Model):
    title = models.CharField(max_length=255, verbose_name="Название документа")
    file = models.FileField(upload_to='documents/', verbose_name="Файл")
    uploaded_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата загрузки")
    pages = models.PositiveIntegerField(default=0, verbose_name="Количество страниц")
    printer = models.ForeignKey(Printer, on_delete=models.CASCADE, verbose_name="Принтер")

    def save(self, *args, **kwargs):
        extension = os.path.splitext(self.file.name)[1].lower()

        try:
            if extension == '.pdf':
                self.pages = self.get_pdf_page_count(self.file)
            # elif extension == '.docx':
            #     self.pages = self.get_docx_page_count(self.file)
            elif extension == '.pptx':
                self.pages = self.get_pptx_page_count(self.file)
            else:
                self.pages = 1
                raise ("")
        except Exception as e:
            pass
            # raise ValidationError(f"Ошибка при обработке файла: {str(e)}")

        # Проверка количества бумаги перед сохранением
        if self.printer.paper_count < self.pages:
            # raise ValidationError(f"Недостаточно бумаги для печати. Нужно {self.pages} листов, а в наличии {self.printer.paper_count}.")
             pass
        else:
            # Если бумаги достаточно, уменьшаем её количество
            self.printer.paper_count -= self.pages
            self.printer.save()

        super().save(*args, **kwargs)

    def get_pdf_page_count(self, file):
        try:
            file.seek(0)
            pdf = PdfReader(file)
            return len(pdf.pages)
        except PdfReadError:
            pass
            # raise ValidationError("Файл PDF поврежден или некорректен.")




    def get_docx_page_count(self, file):
        try:
        # Сохраняем файл временно на диск
            with open('/tmp/temp.docx', 'wb') as temp_file:
                temp_file.write(file.read())

        # Конвертация .docx в .pdf с помощью unoconv
            subprocess.run(['unoconv', '-f', 'pdf', '/tmp/temp.docx'])

        # Открываем и читаем PDF для подсчета страниц
            with open('/tmp/temp.pdf', 'rb') as pdf_file:
                reader = PdfReader(pdf_file)
                page_count = len(reader.pages)

            return page_count

        except Exception as e:
            pass
            # raise ValidationError(f"Ошибка при чтении DOCX: {str(e)}")






    def get_pptx_page_count(self, file):
        try:
            file.seek(0)
            ppt = Presentation(file)
            return len(ppt.slides)
        except Exception as e:
            pass
            # raise ValidationError(f"Ошибка при чтении PPTX: {str(e)}")









class PrinterStatus(models.Model):
    paper_amount = models.PositiveIntegerField(default=100, verbose_name="Количество бумаги (листов)")

    def __str__(self):
        return f"Осталось {self.paper_amount} листов"

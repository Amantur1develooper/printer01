from django.http import HttpResponse
import requests

 # Примерные данные, которые отправляешь

from django.middleware.csrf import get_token

# Проверка ответа



def index(request):
    return render(request, 'main.html')

from django.shortcuts import render, redirect
from .forms import DocumentForm
from .models import Document, PrinterStatus
# headers = {'X-CSRFToken': csrf_token}
def upload_document(request):
    printer_status = PrinterStatus.objects.first()  # Получаем состояние аппарата

    if request.method == 'POST':
        form = DocumentForm(request.POST, request.FILES)
        if form.is_valid():
            document = form.save(commit=False)
            document.pages = form.cleaned_data['pages']
            document.title = form.cleaned_data['title']
            document.file = form.cleaned_data['file']
            document.printer = form.cleaned_data['printer']
            document.save()
            file_document = document.file.path

            url = 'https://4c14-91-247-59-83.ngrok-free.app/api/upload/'

                # Данные для отправки
                # files = {'file': open('document.pdf', 'rb')}
            files = {'file':  open( file_document, 'rb') }
            data = {'title': document.title}

                # Отправка POST-запроса

            response = requests.post(url, files=files, data=data)
            # Проверяем, хватает ли бумаги
            if printer_status and document.pages > printer_status.paper_amount:
                message = f"Не хватает бумаги для печати документа ({document.pages} страниц). Осталось {printer_status.paper_amount} листов."
            else:
                message = f"Документ успешно загружен! Страниц: {document.pages}."
                # URL сервера на ноутбуке


                if response.status_code == 201:
                    message += 'Документ успешно отправлен на печать.'
                else:
                    message += f'Ошибка при отправке документа: {response.status_code}'
                # Обновляем количество бумаги после печати
                if printer_status:
                    printer_status.paper_amount -= document.pages
                    printer_status.save()

            return render(request, 'upload.html', {'form': form, 'message': message})
    else:
        form = DocumentForm()

    return render(request, 'upload.html', {'form': form, 'printer_status': printer_status})

from django.core.files.storage import default_storage

def server(request):

    # Получаем документ с id=50
    doc = Document.objects.get(id=50)
    # URL сервера на ноутбуке
    url = 'https://4c14-91-247-59-83.ngrok-free.app/api/upload/'
    # Данные для отправки
    data = {'title': 'Мой документ'}
    # Получаем полный путь к файлу
    file_path = doc.file.path  # Полный путь к файлу
    # Открываем файл для отправки
    with open(file_path, 'rb') as f:
        files = {'file': f}
        # Отправляем POST-запрос на сервер с файлом и данными
        response = requests.post(url,  files=files, data=data)
    # Обработка ответа
    message = '___'
    if response.status_code == 201:
        message += 'Документ успешно отправлен на печать.'
    else:
        message += f'{file_path} Ошибка при отправке документа: {response.status_code}'

    # except Document.DoesNotExist:
    #     message = 'Документ не найден.'

    # except FileNotFoundError:
    #     message = 'Файл документа не найден.'

    # except Exception as e:
    #     message = f'Произошла ошибка: {str(e)}'

    return render(request, 'go.html', {'message': message})
    # doc = Document.objects.get(id=50)
    # url = 'http://192.168.0.104:8000/api/upload/'

    #             # Данные для отправки
    #             # files = {'file': open('document.pdf', 'rb')}

    # data = {'title': 'Мой документ',}
    # file_path = doc.file.path  # Полный путь к файлу

    # # Открываем файл для отправки
    # # with default_storage.open(file_path, 'rb') as file:
    # files = {'file': open('test.pdf', 'rb')}
    # response = requests.post(url, files=files, data=data)
    # message = '___'
    # if response.status_code == 201:
    #     message += 'Документ успешно отправлен на печать.'
    # else:
    #     message += f'{file_path}Ошибка при отправке документа: {response.status_code}-'

    # return render(request, 'go.html', {'message': message})

def document_list(request):
    documents = Document.objects.all()
    return render(request, 'document_list.html', {'documents': documents})

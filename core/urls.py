from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('upload/', views.upload_document, name='upload_document'),
    path('aa/', views.server, name='server'),
    path('documents/', views.document_list, name='document_list'),
]

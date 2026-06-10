from django.urls import path
from . import views


urlpatterns = [
    path('', views.index_template, name='index'),
    path('daftar/', views.daftar_mahasiswa, name='daftar_mahasiswa'),
    path('tambah/', views.tambah_mahasiswa, name='tambah_mahasiswa'),
    path('<int:pk>/edit/', views.edit_mahasiswa, name='edit_mahasiswa'),
    path('<int:pk>/hapus/', views.hapus_mahasiswa, name='hapus_mahasiswa'),
]
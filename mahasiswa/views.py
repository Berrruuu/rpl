from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required

from .models import Mahasiswa
from .forms import MahasiswaForm


def index(request):
    """Simple HTTP response view."""
    return HttpResponse("Hello, ini modul praktikum RPL Django!")


def index_template(request):
    """Render index page with template and context data."""
    context = {
        'judul': 'Halo Mahasiswa',
        'deskripsi': 'Contoh halaman index menggunakan Django templates dan static files.'
    }
    return render(request, 'mahasiswa/index.html', context)

@login_required(login_url='/accounts/login/')
def daftar_mahasiswa(request):
    mahasiswas = Mahasiswa.objects.order_by('nim')
    return render(request, 'mahasiswa/daftar.html', {'mahasiswas': mahasiswas})


@login_required(login_url='/accounts/login/')
def tambah_mahasiswa(request):
    if request.method == 'POST':
        form = MahasiswaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('daftar_mahasiswa')
    else:
        form = MahasiswaForm()

    return render(request, 'mahasiswa/form.html', {
        'form': form,
        'judul': 'Tambah Mahasiswa',
        'aksi': 'Tambah',
    })


@login_required(login_url='/accounts/login/')
def edit_mahasiswa(request, pk):
    mahasiswa = get_object_or_404(Mahasiswa, pk=pk)
    if request.method == 'POST':
        form = MahasiswaForm(request.POST, instance=mahasiswa)
        if form.is_valid():
            form.save()
            return redirect('daftar_mahasiswa')
    else:
        form = MahasiswaForm(instance=mahasiswa)

    return render(request, 'mahasiswa/form.html', {
        'form': form,
        'judul': 'Edit Mahasiswa',
        'aksi': 'Simpan',
    })


@login_required(login_url='/accounts/login/')
def hapus_mahasiswa(request, pk):
    mahasiswa = get_object_or_404(Mahasiswa, pk=pk)
    if request.method == 'POST':
        mahasiswa.delete()
        return redirect('daftar_mahasiswa')

    return render(request, 'mahasiswa/confirm_delete.html', {'mhs': mahasiswa})



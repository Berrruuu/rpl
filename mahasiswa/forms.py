from django import forms
from .models import Mahasiswa


class MahasiswaForm(forms.ModelForm):
    class Meta:
        model = Mahasiswa
        fields = ['nim', 'nama', 'programstudi', 'angkatan']
        labels = {
            'nim': 'NIM',
            'nama': 'Nama',
            'programstudi': 'Program Studi',
            'angkatan': 'Angkatan',
        }
        widgets = {
            'nim': forms.TextInput(attrs={'placeholder': 'Masukkan NIM'}),
            'nama': forms.TextInput(attrs={'placeholder': 'Masukkan nama lengkap'}),
            'programstudi': forms.TextInput(attrs={'placeholder': 'Masukkan program studi'}),
            'angkatan': forms.NumberInput(attrs={'placeholder': 'Masukkan angkatan'}),
        }

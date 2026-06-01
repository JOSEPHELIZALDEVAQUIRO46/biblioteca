from django.contrib import admin
from .models import Libro, UsuarioBiblioteca, Prestamo

admin.site.register(Libro)
admin.site.register(UsuarioBiblioteca)
admin.site.register(Prestamo)
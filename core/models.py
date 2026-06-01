from django.db import models


class Libro(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=100)
    isbn = models.CharField(max_length=20, unique=True)
    cantidad = models.IntegerField(default=1)

    def __str__(self):
        return self.titulo


class UsuarioBiblioteca(models.Model):
    nombre = models.CharField(max_length=100)
    documento = models.CharField(max_length=20, unique=True)
    correo = models.EmailField()

    def __str__(self):
        return self.nombre


class Prestamo(models.Model):
    ESTADOS = [
        ('Prestado', 'Prestado'),
        ('Devuelto', 'Devuelto'),
    ]

    libro = models.ForeignKey(Libro, on_delete=models.CASCADE)
    usuario = models.ForeignKey(UsuarioBiblioteca, on_delete=models.CASCADE)
    fecha_prestamo = models.DateField(auto_now_add=True)
    fecha_devolucion = models.DateField()
    estado = models.CharField(max_length=20, choices=ESTADOS, default='Prestado')

    def __str__(self):
        return f"{self.libro} - {self.usuario}"
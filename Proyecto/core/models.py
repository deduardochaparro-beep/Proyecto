from django.db import models
from django.contrib.auth.models import User 


class Libro(models.Model):
    titulo = models.CharField(max_length=200, verbose_name="Título del libro")
    autor = models.CharField(max_length=100, verbose_name="Autor")
    categoria = models.CharField(max_length=50, verbose_name="Categoría", default="General")
    precio = models.DecimalField(max_digits=6, decimal_places=2, verbose_name="Precio ($)", default=0.00)
    stock = models.IntegerField(verbose_name="Stock (Disponibles)", default=1)
    fecha_publicacion = models.DateField(verbose_name="Fecha de publicación")
    paginas = models.IntegerField(verbose_name="Número de páginas")
    portada = models.ImageField(upload_to='portadas/', null=True, blank=True, verbose_name="Portada del libro")

    def __str__(self):
        return self.titulo


class Perfil(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    telefono = models.CharField(max_length=20, verbose_name="Teléfono")
    direccion = models.TextField(verbose_name="Dirección")

    def __str__(self):
        return f"Perfil de {self.usuario.username}"


class Reserva(models.Model):
    ESTADOS = [
        ('PENDIENTE', 'Pendiente de Devolución'),
        ('DEVUELTO', 'Devuelto'),
    ]

  
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, verbose_name="Usuario")

    libro = models.ForeignKey(Libro, on_delete=models.CASCADE, verbose_name="Libro Reservado")
    nombre = models.CharField(max_length=100, verbose_name="Nombre del Cliente")
    email = models.EmailField(verbose_name="Correo Electrónico")
    cantidad = models.PositiveIntegerField(default=1, verbose_name="Cantidad Reservada")
    
    fecha_creacion = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Reserva")
    estado = models.CharField(max_length=20, choices=ESTADOS, default='PENDIENTE', verbose_name="Estado")

    def __str__(self):
        return f"Reserva: {self.cantidad} x {self.libro.titulo} ({self.nombre}) - {self.get_estado_display()}"
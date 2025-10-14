from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User

class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.CharField(max_length=250)
    
    def __str__(self):
        return self.nombre
    
class HashTag(models.Model):
    tag = models.CharField(100)
    def __str__(self):
        return self.tag
# class Autor(models.Model):
#     nombre = models.CharField(max_length=100)
#     email = models.EmailField(blank=True, null=True)
#     def __str__(self):
#         return f"{self.nombre} - {self.email}"
    
class Post(models.Model):
    titulo = models.CharField(max_length=200)
    categoria = models.ForeignKey(Categoria,on_delete=models.CASCADE)
    contenido = models.TextField()
    autor = models.ForeignKey(User, on_delete=models.CASCADE)
    fecha_publicacion = models.DateTimeField(auto_now_add=True)
    publicado= models.BooleanField(default=True)
    tags = models.ManyToManyField(HashTag,blank=True, null=True)
    def __str__(self):
        return self.titulo

    def get_absolute_url(self):
        return reverse('blog:detalle_post', args=[str(self.id)])

class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=8, decimal_places=2)
    categoria = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre

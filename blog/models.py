from django.db import models
from django.urls import reverse
from django.contrib.auth.models import User


class Post(models.Model):
    usuario = models.ManyToManyField(User)
    titulo = models.CharField(max_length=200)
    contenido = models.TextField()
    autor = models.CharField(max_length=100)
    fecha_publicacion = models.DateTimeField(auto_now_add=True)
    publicado= models.BooleanField(default=True)
    def __str__(self):
        return self.titulo

    def get_absolute_url(self):
        return reverse('blog:detalle_post', args=[str(self.id)])

from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Post
from django.views import View



def saludar(request):
    return HttpResponse('Hola Django')

def saludarNombre(request):
    nombre = 'Pedro'
    edad = 44
    return render(request,'blog/saludar.html',{'nombre':nombre,'edad':edad})




class SaludarView(View):
    def get(self, request):
        return HttpResponse('Hola Django')

def listarPosts(request):
    posts = Post.objects.all()
    return render(request,'blog/lista_posts.html',{'posts':posts})

class PostListView(ListView):
    model = Post
    template_name = 'blog/lista_posts.html'
    context_object_name = 'posts'


def detalle_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'blog/detalle_post2.html', {'post': post})

class PostDetailView(DetailView):
    model = Post
    template_name = 'blog/detalle_post.html'

class PostCreateView(CreateView):
    model = Post
    template_name = 'blog/post_form.html'
    fields = ['titulo', 'contenido', 'autor']

class PostUpdateView(UpdateView):
    model = Post
    template_name = 'blog/post_form.html'
    fields = ['titulo', 'contenido', 'autor']

class PostDeleteView(DeleteView):
    model = Post
    template_name = 'blog/post_confirm_delete.html'
    success_url = reverse_lazy('blog:lista_posts')

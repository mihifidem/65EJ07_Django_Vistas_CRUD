from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.generic import CreateView,TemplateView,ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Post,Categoria,HashTag
from django.views import View
from django.contrib.auth.models import User
from .forms import ProductoForm
from .models import Producto

class ProductoDeleteView(DeleteView):
    model = Producto
    template_name = 'blog/producto_confirmar_eliminacion.html'
    success_url = reverse_lazy('blog:productos_lista')

def eliminar_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        producto.delete()
        return redirect('blog:productos_lista')
    return render(request, 'blog/producto_confirmar_eliminacion.html', {'producto': producto})

class ProductoUpdateView(UpdateView):
    model = Producto
    fields = ['nombre', 'precio', 'categoria']
    template_name = 'blog/producto_form.html'
    success_url = reverse_lazy('blog:productos_lista')


def editar_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        form = ProductoForm(request.POST, instance=producto)
        if form.is_valid():
            form.save()  
            return redirect('blog:productos_lista')
    else:
        form = ProductoForm(instance=producto)
        return render(request, 'blog/producto_form.html', {'form': form})

class ProductoCreateView(CreateView):
    model= Producto
    fields = ['nombre', 'precio', 'categoria']
    template_name = 'blog/producto_form.html'
    success_url = reverse_lazy('blog:productos_lista')
    def get_success_url(self):
        if self.object.categoria == 'Ofertas':
            return reverse_lazy('blog:ofertas_lista')
        return reverse_lazy('blog:productos_lista')
    
   

    def get_initial(self):
        initial = super().get_initial()
        initial['categoria'] = 'General'
        return initial



    
    
    
def crear_producto(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save() 
            return redirect('blog:productos_lista')
    else:
        form = ProductoForm()
        return render(request, 'blog/producto_form.html', {'form': form})

def lista_productos(request):
    productos = Producto.objects.all()
    return render(request, 'blog/lista.html', {'productos': productos})

class Ofertas(TemplateView):
    template_name = 'blog/ofertas_lista.html'

class HomeView(TemplateView):
    template_name = 'blog/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = "Bienvenido al sitio"
        context['usuario'] = "Luis"
       

        return context


def home(request):
    usuario="Mateo"
    titulo="Bienvenido a la web"
    
    return render(request,"blog/home.html",{"usuario":usuario,"titulo":titulo})


def saludar(request):
    return HttpResponse('Hola Django')

def saludarNombre(request):
    nombre = 'Pedro'
    edad = 44
    return render(request,'blog/saludar.html',{'nombre':nombre,'edad':edad})

class HashtagListView(ListView):
    model = HashTag
    template_name = "blog/lista_hashtags.html"
    context_object_name = "hashtags" 
    



class SaludarView(View):
    def get(self, request):
        return HttpResponse('Hola Django')

def listarPosts(request):
    posts = Post.objects.all()
    return render(request,'blog/lista_posts.html',{'posts':posts})
class UserListView(ListView):
    model = User 
    template_name = 'blog/lista_users.html'
    context_object_name= "users"
    
class PostListView(ListView):
    model = Post
    template_name = 'blog/lista_posts.html'
    context_object_name = 'posts'
    
class CategoriaListView(ListView):
    model = Categoria
    template_name = 'blog/lista_categorias.html'
    context_object_name = 'categorias'
    


def detalle_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'blog/detalle_post2.html', {'post': post})
class CategoriaDetailView(DetailView):
    model = Categoria
    template_name = "blog/detalle_categoria.html"
class UserDetailView(DetailView):
    model = User
    template_name = 'blog/detalle_user.html'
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

from django.urls import path
from .views import Ofertas,ProductoCreateView,HomeView,CategoriaDetailView, CategoriaListView, HashtagListView,UserDetailView,UserListView,SaludarView,PostListView, PostDetailView, PostCreateView, PostUpdateView, PostDeleteView
from . import views
app_name = 'blog'

urlpatterns = [
    path('categoria/<int:pk>',CategoriaDetailView.as_view(), name="detalle_categoria"),
    path('categorias/',CategoriaListView.as_view(),name="lista_categorias"),
    path('hashtags/',HashtagListView.as_view(),name="lista_hashtags"),
    path('user/<int:pk>',UserDetailView.as_view(),name="detalle_user"),
    path('users/',UserListView.as_view(),name='lista_users'),
    path('posts/', PostListView.as_view(), name='lista_posts'),
    path('posts2/', views.listarPosts, name='listar_posts2'),
    path('post/<int:pk>/', PostDetailView.as_view(), name='detalle_post'),
    path('post2/<int:pk>/', views.detalle_post, name='detalle_post2'),
    path('post/nuevo/', PostCreateView.as_view(), name='post_create'),
    path('post/<int:pk>/editar/', PostUpdateView.as_view(), name='post_update'),
    path('post/<int:pk>/eliminar/', PostDeleteView.as_view(), name='post_delete'),
    path('saludar/',views.saludar,name='saludar'),
    path('saludar2/',SaludarView.as_view(),name='saludar2'),
    path('saludar3/',views.saludarNombre,name='saludarNombre'),
    path('home1',HomeView.as_view(),name='home1'),
    path('home2',views.home,name='home2'),
    path('productos/', views.lista_productos, name='productos_lista'),
    # path('productos/crear/', views.crear_producto, name='producto_crear'),
    path('productos/crear/', ProductoCreateView.as_view(), name='producto_crear'),
    path('ofertas/', Ofertas.as_view(), name='ofertas_lista'),
    path('productos/editar/<int:pk>/', views.editar_producto, name='producto_editar'),
    # path('productos/eliminar/<int:pk>/', views.eliminar_producto, name='producto_eliminar'),
    path('productos/eliminar/<int:pk>/', views.eliminar_producto, name='producto_eliminar'),

]



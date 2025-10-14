from django.contrib import admin
from .models import Post, HashTag, Categoria

admin.site.register(Categoria)
admin.site.register(HashTag)

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'autor','publicado')
    search_fields = ('titulo','autor')
    list_filter = ('publicado',)


from django.contrib import admin

from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title','slug','author','publish','status')
    list_filter = ('status','created','publish','author')
    search_fields = ('title','body','author')
    prepopulated_fields = {'slug':('title',)}
    date_hierarchy = 'publish'
    raw_id_fields = ('author',)
    ordering = ('status','publish')


from .models import Comments
@admin.register(Comments)
class CommentsAdmin(admin.ModelAdmin):
    list_display = ('name','post','created','active')
    list_filter = ('active','created','updated')
    search_fields = ('name','body')

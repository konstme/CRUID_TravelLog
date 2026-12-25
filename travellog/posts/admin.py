from django.contrib import admin
from .models import Comment, Destination, TravelPost


@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'slug')
    search_fields = ('title',)
    prepopulated_fields = {'slug': ('title',)}


@admin.register(TravelPost)
class TravelPostAdmin(admin.ModelAdmin):
    list_display = ('id', 'text', 'author', 'destination', 'pub_date')
    search_fields = ('text',)
    list_filter = ('destination', 'pub_date')
    empty_value_display = '-пусто-'


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('id', 'text', 'author', 'post', 'created')
    search_fields = ('text',)
    list_filter = ('created',)

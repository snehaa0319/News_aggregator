from django.contrib import admin
from .models import Source, Topic, Article


@admin.register(Source)
class SourceAdmin(admin.ModelAdmin):
    list_display = ('name', 'rss_url')


@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ('name',)


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'source', 'published', 'sentiment')
    list_filter = ('source',)
    search_fields = ('title', 'summary')




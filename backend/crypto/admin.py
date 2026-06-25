from django.contrib import admin
from unfold.admin import ModelAdmin, TabularInline, StackedInline
from .models import (
    CryptoCourse, CryptoVideoTopic, CryptoVideo,
    CryptoVideoChapter, CryptoVideoProgress, CryptoVideoNote,
)


class CryptoVideoTopicInline(TabularInline):
    model = CryptoVideoTopic
    extra = 1
    fields = ['order', 'name', 'slug', 'is_free_preview']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(CryptoCourse)
class CryptoCourseAdmin(ModelAdmin):
    list_display = ['display_name', 'name', 'price_display', 'is_active', 'order']
    list_filter = ['is_active']
    list_editable = ['is_active', 'order']
    search_fields = ['display_name', 'name']
    prepopulated_fields = {'name': ('display_name',)}
    inlines = [CryptoVideoTopicInline]
    fieldsets = [
        (None, {'fields': ['name', 'display_name', 'price_inr', 'is_active', 'order']}),
        ('Content', {'fields': ['description', 'long_description', 'thumbnail_url']}),
    ]


class CryptoVideoInline(TabularInline):
    model = CryptoVideo
    extra = 1
    fields = ['order', 'title', 'slug', 'video_url', 'thumbnail_url']
    prepopulated_fields = {'slug': ('title',)}


@admin.register(CryptoVideoTopic)
class CryptoVideoTopicAdmin(ModelAdmin):
    list_display = ['course', 'name', 'order', 'is_free_preview']
    list_filter = ['course', 'is_free_preview']
    search_fields = ['name', 'course__display_name']
    prepopulated_fields = {'slug': ('name',)}
    inlines = [CryptoVideoInline]


class CryptoVideoChapterInline(TabularInline):
    model = CryptoVideoChapter
    extra = 1
    fields = ['timestamp_seconds', 'title', 'order']


@admin.register(CryptoVideo)
class CryptoVideoAdmin(ModelAdmin):
    list_display = ['title', 'topic', 'order']
    list_filter = ['topic__course', 'topic']
    search_fields = ['title', 'slug']
    prepopulated_fields = {'slug': ('title',)}
    inlines = [CryptoVideoChapterInline]


@admin.register(CryptoVideoProgress)
class CryptoVideoProgressAdmin(ModelAdmin):
    list_display = ['user', 'video', 'completed', 'position_seconds', 'updated_at']
    list_filter = ['completed']
    search_fields = ['user__email', 'video__title']
    readonly_fields = ['updated_at']


@admin.register(CryptoVideoNote)
class CryptoVideoNoteAdmin(ModelAdmin):
    list_display = ['user', 'video', 'timestamp_seconds', 'created_at']
    search_fields = ['user__email', 'video__title']
    readonly_fields = ['created_at']

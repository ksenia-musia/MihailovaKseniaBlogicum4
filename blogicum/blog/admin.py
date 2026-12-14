"""Настройки административной панели приложения blog."""

from django.contrib import admin

from .models import Category, Comment, Location, Post


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """Админ-панель для категорий."""


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    """Админ-панель для местоположений."""


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    """Админ-панель для публикаций."""


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    """Админ-панель для комментариев."""

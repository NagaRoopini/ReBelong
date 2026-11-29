
from django.contrib import admin
from .models import Item


@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'item_type',
        'category',
        'location',
        'status',
        'created_at',
    )

    list_filter = (
        'item_type',
        'category',
        'status',
    )

    search_fields = (
        'title',
        'location',
        'description',
        'contact_email',
    )

    ordering = ('-created_at',)

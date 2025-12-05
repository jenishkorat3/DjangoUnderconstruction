from django.contrib import admin
from .models import UnderConstruction


@admin.register(UnderConstruction)
class UnderConstructionAdmin(admin.ModelAdmin):
    list_display = ('id', 'note', 'duration', 'is_under_construction')
    fields = ('note', 'duration', 'is_under_construction')

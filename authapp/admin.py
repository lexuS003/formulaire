# authapp/admin.py - REMETTRE LE CONTENU
from django.contrib import admin
from .models import UtilisateurSimple

@admin.register(UtilisateurSimple)
class UtilisateurSimpleAdmin(admin.ModelAdmin):
    list_display = ('nom', 'email', 'date_inscription')
    search_fields = ('nom', 'email')
    list_filter = ('date_inscription',)
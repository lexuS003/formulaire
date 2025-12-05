# authapp/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.formulaire_inscription, name='formulaire'),
    path('liste/', views.liste_utilisateurs, name='liste'),
]
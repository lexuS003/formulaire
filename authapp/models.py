# authapp/models.py
from django.db import models

class UtilisateurSimple(models.Model):
    nom = models.CharField(max_length=100)
    email = models.EmailField()
    telephone = models.CharField(max_length=15, blank=True)  # AJOUT
    mot_de_passe = models.CharField(max_length=100)
    date_inscription = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.nom
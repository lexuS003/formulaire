# authapp/views.py
from django.shortcuts import render, redirect
from .forms import InscriptionForm
from .models import UtilisateurSimple

def formulaire_inscription(request):
    message = None
    
    if request.method == 'POST':
        form = InscriptionForm(request.POST)
        if form.is_valid():
            utilisateur = form.save()
            message = {
                'type': 'success',
                'text': f'Inscription réussie pour {utilisateur.nom} !'
            }
            form = InscriptionForm()
    else:
        form = InscriptionForm()
    
    return render(request, 'formulaire.html', {
        'form': form,
        'message': message
    })

def liste_utilisateurs(request):
    utilisateurs = UtilisateurSimple.objects.all().order_by('-date_inscription')
    return render(request, 'liste.html', {'utilisateurs': utilisateurs})
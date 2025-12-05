# authapp/forms.py
from django import forms
from .models import UtilisateurSimple

class InscriptionForm(forms.ModelForm):
    confirmer_mot_de_passe = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'input input-bordered w-full',
            'placeholder': 'Confirmer le mot de passe'
        })
    )
    
    class Meta:
        model = UtilisateurSimple
        fields = ['nom', 'email', 'telephone', 'mot_de_passe']  # AJOUT telephone
        widgets = {
            'nom': forms.TextInput(attrs={
                'class': 'input input-bordered w-full',
                'placeholder': 'Votre nom complet'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'input input-bordered w-full',
                'placeholder': 'exemple@email.com'
            }),
            'telephone': forms.TextInput(attrs={  # AJOUT
                'class': 'input input-bordered w-full',
                'placeholder': '+243 81 234 5678'
            }),
            'mot_de_passe': forms.PasswordInput(attrs={
                'class': 'input input-bordered w-full',
                'placeholder': 'Votre mot de passe'
            }),
        }
    
    def clean(self):
        cleaned_data = super().clean()
        mot_de_passe = cleaned_data.get('mot_de_passe')
        confirmer = cleaned_data.get('confirmer_mot_de_passe')
        
        if mot_de_passe and confirmer and mot_de_passe != confirmer:
            raise forms.ValidationError("Les mots de passe ne correspondent pas")
        
        # Validation optionnelle du téléphone
        telephone = cleaned_data.get('telephone', '')
        if telephone and not telephone.replace(' ', '').replace('+', '').isdigit():
            raise forms.ValidationError("Numéro de téléphone invalide")
        
        return cleaned_data
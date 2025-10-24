from django import forms
from .models import Candidate

class CandidateForm(forms.ModelForm):
    accept_terms = forms.BooleanField(label="Je certifie l'exactitude des informations"  , required=False)

    class Meta:
        model = Candidate
        fields = [
            'nom','prenoms','email','telephone','date_naissance','lieu_naissance',
            'niveau_etudes','etablissement_origine','concours_souhaite',
            'extrait_naissance','certificat','lettre_motivation','diplome','photo'
        ]
        widgets = {
            'date_naissance': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean(self):
        cleaned = super().clean()
        # Example: ensure at least one justificatif is provided
        if not (cleaned.get('extrait_naissance') or cleaned.get('diplome')):
            raise forms.ValidationError("Veuillez fournir au moins l'extrait de naissance ou le diplôme.")
        return cleaned

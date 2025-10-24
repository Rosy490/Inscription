from django.db import models
from django.utils import timezone
from django.utils.text import slugify
import uuid

class Candidate(models.Model):
    NIVEAU_CHOICES = [
        ('BAC', 'BAC'),
        ('LICENCE', 'Licence'),
    ]

    CONCOURS_CHOICES = [
        ('prepa', 'prepa'),
        ('cycle normal ', 'cycle normal'),
        ('Master', 'Master'),
        ('Ingenieur', 'Ingenieur'),
    ]

    application_number = models.CharField(max_length=20, unique=True, editable=False)
    nom = models.CharField(max_length=100)
    prenoms = models.CharField(max_length=150)
    email = models.EmailField()
    telephone = models.CharField(max_length=30, blank=True)
    date_naissance = models.DateField(null=True, blank=True)
    lieu_naissance = models.CharField(max_length=120, blank=True)

    niveau_etudes = models.CharField(max_length=20, choices=NIVEAU_CHOICES)
    etablissement_origine = models.CharField(max_length=150)
    concours_souhaite = models.CharField(max_length=20, choices=CONCOURS_CHOICES)

    extrait_naissance = models.FileField(upload_to='justificatifs/extraits/', blank=True, null=True)
    certificat = models.FileField(upload_to='justificatifs/certificats/', blank=True, null=True)
    lettre_motivation = models.FileField(upload_to='justificatifs/lettres/', blank=True, null=True)
    diplome = models.FileField(upload_to='justificatifs/diplomes/', blank=True, null=True)
    photo = models.ImageField(upload_to='photos/', blank=True, null=True)

    date_inscription = models.DateTimeField(default=timezone.now)

    def save(self, *args, **kwargs):
        if not self.application_number:
            # Generate ESATIC-YYYY-XXXX
            year = timezone.now().year
            suffix = uuid.uuid4().hex[:6].upper()
            self.application_number = f"ESATIC-{year}-{suffix}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.application_number} — {self.nom} {self.prenoms}"

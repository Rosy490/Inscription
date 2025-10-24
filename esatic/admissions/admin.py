from django.contrib import admin
from .models import Candidate

@admin.register(Candidate)
class CandidateAdmin(admin.ModelAdmin):
    list_display = ('application_number','nom','prenoms','concours_souhaite','niveau_etudes','date_inscription')
    search_fields = ('application_number','nom','prenoms','email')
    list_filter = ('concours_souhaite','niveau_etudes','date_inscription')

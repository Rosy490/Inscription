from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from .forms import CandidateForm
from .models import Candidate

def home(request):
    return render(request, 'admissions/home.html')

def apply(request):
    if request.method == 'POST':
        form = CandidateForm(request.POST, request.FILES)
        if form.is_valid():
            candidate = form.save()
            return redirect('receipt', application_number=candidate.application_number)
    else:
        form = CandidateForm()
    return render(request, 'admissions/candidate_form.html', {'form': form})

def receipt(request, application_number):
    candidate = get_object_or_404(Candidate, application_number=application_number)
    return render(request, 'admissions/receipt.html', {'candidate': candidate})

def success(request):
    return render(request, 'admissions/success.html')

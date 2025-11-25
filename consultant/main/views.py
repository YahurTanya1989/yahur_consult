from django.shortcuts import render
from django.http import HttpResponse


def index(request):
    return render(request, 'main/index.html', {'title': 'Главная'})

def cases(request):
    return render(request, 'main/cases.html')

def casestwo(request):
    return render(request, 'main/casestwo.html')

def casesthree(request):
    return render(request, 'main/casesthree.html')

def services(request):
    return render(request, 'main/services.html')

def contact(request):
    return render(request, 'main/contact.html')

def legal_form(request):
    return render(request, 'main/organization_form.html')

def physical_form(request):
    return render(request, 'main/physical_form.html')
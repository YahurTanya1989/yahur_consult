from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('index/', views.index, name='index'),
    path('cases/', views.cases, name='cases'),
    path('casestwo/', views.casestwo, name='casestwo'),
    path('casesthree/', views.casesthree, name='casesthree'),
    path('services/', views.services, name='services'),
    path('contact/', views.contact, name='contact'),
    path('organization_form/', views.legal_form, name='organization_form'),
    path('physical_form/', views.physical_form, name='physical_form'),
]

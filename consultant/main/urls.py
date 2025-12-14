from django.urls import path
from . import views
# from .views import send_form



urlpatterns = [
    path('', views.index, name='index'),
    path('index/', views.index, name='index'),
    path('cases/', views.cases, name='cases'),
    path('casestwo/', views.casestwo, name='casestwo'),
    path('casesthree/', views.casesthree, name='casesthree'),
    path('services/', views.services, name='services'),
    path('contact/', views.contact, name='contact'),
    path('organization_form/', views.organization_form, name='organization_form'),
    path('physical_form/', views.physical_form, name='physical_form'),
    # path('send-form/', send_form, name='send_form'),
    path('submit_credit_form_fiz/', views.submit_credit_form_fiz, name='submit_credit_form_fiz'),
    path('success/', views.success_page, name='success_page'),
    path('submit_credit_form_org/', views.submit_credit_form_org, name='submit_credit_form_org'),
    # path('success/', views.success_page_org, name='success_page_org'),
]

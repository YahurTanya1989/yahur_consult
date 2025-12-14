from django import forms
from .models import ArticlePhysical
from .models import ArticleOrganization
from phonenumber_field.formfields import PhoneNumberField


class ArticlePhysicalForm(forms.ModelForm):
    personal_data_agreement = forms.BooleanField(
        required=True,
        error_messages={'required': 'Необходимо согласие на обработку персональных данных'}
    )

    class Meta:
        model = ArticlePhysical
        fields = ['physical_name', 'phone_number', 'email', 'text']
        widgets = {
            'physical_name': forms.TextInput(attrs={
                'placeholder': 'ФИО',
                'class': 'form-control'
            }),
            'phone_number': forms.TextInput(attrs={
                'placeholder': 'Номер телефона',
                'class': 'form-control'
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'Email',
                'class': 'form-control'
            }),
            'text': forms.TextInput(attrs={
                'placeholder': 'Цель кредитования',
                'class': 'form-control'
            }),
        }
        labels = {
            'physical_name': '',
            'phone_number': '',
            'email': '',
            'text': '',
        }

class ArticleOrganizationForm(forms.ModelForm):
    personal_data_agreement = forms.BooleanField(
        required=True,
        error_messages={'required': 'Необходимо согласие на обработку персональных данных'}
    )
    phone_number = PhoneNumberField(
        required=True,
        error_messages={
            'invalid': 'Введите номер в формате +375XXXXXXXXX'
        }
    )
    class Meta:
        model = ArticleOrganization
        fields = ['organization_name', 'taxpayer_number', 'phone_number', 'email', 'text']
        widgets = {
            'organization_name': forms.TextInput(attrs={
                'placeholder': 'Наименование организации',
                'class': 'form-control'
            }),
            'taxpayer_number': forms.TextInput(attrs={
                'placeholder': 'УНП',
                'class': 'form-control'
            }),
            'phone_number': forms.TextInput(attrs={
                'placeholder': 'Номер телефона',
                'class': 'form-control'
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'Email',
                'class': 'form-control'
            }),
            'text': forms.TextInput(attrs={
                'placeholder': 'Цель кредитования',
                'class': 'form-control'
            }),
        }
        labels = {
            'organization_name': '',
            'taxpayer_number': '',
            'phone_number': '',
            'email': '',
            'text': '',
        }
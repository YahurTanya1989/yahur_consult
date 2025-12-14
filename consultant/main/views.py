# from django.shortcuts import render
# from django.core.mail import send_mail
# from django.http import HttpResponse

from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from .forms import ArticlePhysicalForm
from .forms import ArticleOrganizationForm
#from .models import ArticlePhysical
#import json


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

def organization_form(request):
    return render(request, 'main/organization_form.html')

def physical_form(request):
    return render(request, 'main/physical_form.html')

# def send_form(request):
#     if request.method == "POST":
#         fio = request.POST.get("fio")
#         phone = request.POST.get("phone")
#         email = request.POST.get("email")
#         credit_goal = request.POST.get("credit_goal")
#         agree = request.POST.get("agree")
#
#         if not agree:
#             return HttpResponse("Ошибка: нужно согласие на обработку персональных данных.")
#
#         message = f"""
# Новая заявка с сайта:
#
# ФИО: {fio}
# Телефон: {phone}
# Email: {email}
# Цель кредита: {credit_goal}
#         """
#
#         send_mail(
#             subject="Новая заявка с формы",
#             message=message,
#             from_email=None,               # Django возьмёт DEFAULT_FROM_EMAIL
#             recipient_list=["admin@example.com"],  # ← Email администратора 2 ящик, ящик получателя
#         )
#
#         return HttpResponse("Форма успешно отправлена!")
#
#     return HttpResponse("Метод не поддерживается")

def submit_credit_form_fiz(request):
    if request.method == 'POST':
        form = ArticlePhysicalForm(request.POST)

        if form.is_valid():
            # Проверяем согласие на обработку данных
            personal_data_agreement = request.POST.get('personal_data_agreement', False)

            if not personal_data_agreement:
                if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                    return JsonResponse({
                        'success': False,
                        'errors': {'personal_data_agreement': ['Необходимо согласие на обработку персональных данных']}
                    })
                messages.error(request, 'Необходимо согласие на обработку персональных данных')
                return redirect(request.META.get('HTTP_REFERER', '/'))

            # Сохраняем данные
            credit_request_fiz = form.save()

            # # Для AJAX запросов
            # if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            #     return JsonResponse({
            #         'success': True,
            #         'message': 'Ваша заявка успешно отправлена!',
            #         'id': credit_request_fiz.id
            #     })

            # Для обычных POST запросов
            messages.success(request, 'Ваша заявка успешно отправлена!')
            return redirect('success_page')


        else:
            # Обработка ошибок валидации
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({
                    'success': False,
                    'errors': form.errors
                })

            messages.error(request, 'Пожалуйста, исправьте ошибки в форме.')
            return redirect(request.META.get('HTTP_REFERER', '/'))

    # GET запрос
    return redirect('/')


# def success_page(request):
#     return render(request, 'success.html')

def submit_credit_form_org(request):
    if request.method == 'POST':
        form = ArticleOrganizationForm(request.POST)

        if form.is_valid():  # ← ВАЖНЕЙШАЯ СТРОКА
            credit_request_org = form.save()
            return redirect('success')
        else:
            print(form.errors)  # ← ПОКАЖЕТ, ЧТО ИМЕННО НЕ ТАК
            return render(request, 'success.html', {
                'form': form
            })

    else:
        form = ArticleOrganizationForm()

    return render(request, 'success.html', {
        'form': form
    })

def success_page(request):
    return render(request, 'success.html')
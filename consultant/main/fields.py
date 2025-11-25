from django.db import models
from django.core.validators import RegexValidator

class PhoneNumberField(models.CharField):
    def __init__(self, *args, **kwargs):
        # Указываем максимальную длину, например, 20, и валидатор
        kwargs.setdefault('max_length', 20)
        kwargs.setdefault('validators', [
            RegexValidator(
                regex=r'^[\d+\s()-]*$',
                message='Введите номер телефона, содержащий только цифры, пробелы, скобки, плюсы и дефисы.',
            ),
        ])
        super().__init__(*args, **kwargs)
from django.db import models
from .fields import PhoneNumberField

# class Contact(models.Model):
#     phone = PhoneNumberField('Номер телефона', max_length=120)

class ArticlePhysical(models.Model):
    physical_name = models.CharField('ФИО', max_length=120)
    phone_number = PhoneNumberField('Номер телефона', max_length=120)
    email = models.EmailField('Email', max_length=120)
    text = models.TextField('Цель кредитования', max_length=500)


    def __str__(self):
        return self.physical_name


    class Meta:
        verbose_name = 'Физическое лицо'
        verbose_name_plural = 'Физические лица'


class ArticleOrganization(models.Model):
    organization_name = models.CharField('Наименование организации', max_length=120)
    taxpayer_number = models.CharField('УНП', max_length=9)
    phone_number = PhoneNumberField('Номер телефона', max_length=120)
    email = models.EmailField('Email', max_length=120)
    text = models.TextField('Цель кредитования', max_length=500)

    # этот метод объясняется в уроке 8, вернуться к нему
    def __str__(self):
        return self.organization_name

    class Meta:
        verbose_name = 'Юридическое лицо'
        verbose_name_plural = 'Юридические лица'


class Mail(models.Model):
    mail = models.EmailField(unique=True, verbose_name='Почта')

    def str(self):
        return self.mail

    class Meta:
        verbose_name = 'Почта'
        verbose_name_plural = 'Почты'

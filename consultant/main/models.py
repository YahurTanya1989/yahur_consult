from django.db import models
from .fields import PhoneNumberField

# class Contact(models.Model):
#     phone = PhoneNumberField('Номер телефона', max_length=120)

class ArticlePhysical(models.Model):
    physical_name = models.CharField('ФИО', max_length=120)
    phone_number = PhoneNumberField('Номер телефона', max_length=120)
    email = models.EmailField('Email', max_length=120)
    text = models.TextField('Цель кредитования', max_length=500)

    #этот метод объясняется в уроке 8, вернуться к нему
    def __str__(self):
        return self.physical_name


    class Meta:
        db_table = 'article_physical'


class ArticleOrganization(models.Model):
    organization_name = models.CharField('ФИО', max_length=120)
    taxpayer_number = models.IntegerField('УНП', max_length=9)
    phone_number = PhoneNumberField('Номер телефона', max_length=120)
    email = models.EmailField('Email', max_length=120)
    text = models.TextField('Цель кредитования', max_length=500)

    # этот метод объясняется в уроке 8, вернуться к нему
    def __str__(self):
        return self.organization_name
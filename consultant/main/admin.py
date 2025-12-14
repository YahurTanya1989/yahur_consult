from django.contrib import admin

from .models import ArticlePhysical
from .models import ArticleOrganization

admin.site.register(ArticlePhysical)
admin.site.register(ArticleOrganization)

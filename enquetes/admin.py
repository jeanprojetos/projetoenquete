
from django.contrib import admin
from .models import Pergunta, Opcao

# Isso permite adicionar opções direto na tela da pergunta
class OpcaoInline(admin.TabularInline):
    model = Opcao
    extra = 3

class PerguntaAdmin(admin.ModelAdmin):
    fieldsets = [
        (None,               {'fields': ['texto_pergunta']}),
        ('Informação de Data', {'fields': ['data_publicacao']}),
    ]
    inlines = [OpcaoInline]

admin.site.register(Pergunta)
from django.db import models

# Create your models here.
class Questao(models.Model):
    pergunta = models.CharField(max_length=200)
    opcao1 = models.CharField(max_length=100)
    opcao2 = models.CharField(max_length=100)
    opcao3 = models.CharField(max_length=100)
    resposta_correta = models.CharField(max_length=100)

    def __str__(self):
        return self.pergunta
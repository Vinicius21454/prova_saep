from django.db import models
from django.contrib.auth.models import User

class Produto(models.Model):
    TIPOS = [
        ("smartphone", "smartphone"),
        ("notebook", "notebook"),
        ("televisao", "televisao"),
    ]
    nome = models.CharField(max_length=150)
    tipo = models.CharField(max_length=20, choices=TIPOS)
    tensao = models.CharField(max_length=20, blank=True, null=True)
    dimensoes = models.CharField(max_length=50, blank=True, null=True)
    resolucao = models.CharField(max_length=50, blank=True, null=True)
    capacidade = models.CharField(max_length=50, blank=True, null=True)
    conectividade = models.CharField(max_length=100, blank=True, null=True)
    quantidade = models.IntegerField(default=0)
    estoque_minimo = models.IntegerField(default=0)
    preco = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    descricao = models.TextField(blank=True, null=True)
    ativo = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    @property
    def em_alerta(self):
        return self.quantidade < self.estoque_minimo

    def __str__(self):
        return self.nome


class Movimentacao(models.Model):
    TIPOS = [
        ("entrada", "entrada"),
        ("saida", "saida"),
    ]
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    tipo = models.CharField(max_length=10, choices=TIPOS)
    quantidade = models.PositiveIntegerField()
    data_hora = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if self.tipo == 'entrada':
            self.produto.quantidade += self.quantidade
        elif self.tipo == 'saida':
            if self.produto.quantidade < self.quantidade:
                raise ValueError("Saída maior que estoque disponível (RF09)")
            self.produto.quantidade -= self.quantidade
        self.produto.save()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.tipo} - {self.produto.nome} ({self.quantidade})"

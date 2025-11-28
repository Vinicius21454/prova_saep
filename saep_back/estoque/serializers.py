from rest_framework import serializers
from .models import Produto, Movimentacao

class ProdutoSerializer(serializers.ModelSerializer):
    em_alerta = serializers.SerializerMethodField()

    class Meta:
        model = Produto
        fields = '__all__'

    def get_em_alerta(self, obj):
        return obj.quantidade < obj.estoque_minimo


class MovimentacaoSerializer(serializers.ModelSerializer):
    usuario = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Movimentacao
        fields = '__all__'

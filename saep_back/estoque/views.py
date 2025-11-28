from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated, AllowAny
from .models import Produto, Movimentacao
from .serializers import ProdutoSerializer, MovimentacaoSerializer
from rest_framework.decorators import action
from rest_framework.response import Response



class ProdutoViewSet(viewsets.ModelViewSet):
    queryset = Produto.objects.filter(ativo=True)
    serializer_class = ProdutoSerializer
    

    def get_permissions(self):
        # Permite listar sem login, mas exige login para criar/editar/deletar
        if self.action in ['list', 'retrieve']:
            return [AllowAny()]
        return [IsAuthenticated()]


class MovimentacaoViewSet(viewsets.ModelViewSet):
    queryset = Movimentacao.objects.all()
    serializer_class = MovimentacaoSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(usuario=self.request.user)

    @action(detail=False, methods=['post'])
    def entrada(self, request):
        data = request.data.copy()
        data['tipo'] = 'entrada'
        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(serializer.data)

    @action(detail=False, methods=['post'])
    def saida(self, request):
        data = request.data.copy()
        data['tipo'] = 'saida'
        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(serializer.data)
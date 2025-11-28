from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProdutoViewSet, MovimentacaoViewSet

router = DefaultRouter()
router.register(r'produtos', ProdutoViewSet, basename='produtos')
router.register(r'movimentacoes', MovimentacaoViewSet, basename='movimentacoes')

custom_urls = [
    path('movimentacoes/entrada/', MovimentacaoViewSet.as_view({'post': 'entrada'}), name='movimentacao-entrada'),
    path('movimentacoes/saida/', MovimentacaoViewSet.as_view({'post': 'saida'}), name='movimentacao-saida'),
]

urlpatterns = [
    path('', include(router.urls)),
] + custom_urls

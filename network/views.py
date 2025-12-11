from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters

from .models import NetworkNode
from .serializers import NetworkNodeSerializer
from .filters import NetworkNodeFilter
from .permissions import IsActiveEmployee


class NetworkNodeViewSet(viewsets.ModelViewSet):
    """
    ViewSet для управления элементами сети.
    Предоставляет полный CRUD API.
    """
    queryset = NetworkNode.objects.all()
    serializer_class = NetworkNodeSerializer
    permission_classes = [IsActiveEmployee]

    # Фильтрация и поиск
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter
    ]
    filterset_class = NetworkNodeFilter
    search_fields = ['name', 'email', 'city', 'country']
    ordering_fields = ['name', 'created_at', 'debt']

    def get_queryset(self):
        """
        Оптимизация запросов через select_related и prefetch_related
        """
        return NetworkNode.objects.select_related('supplier') \
            .prefetch_related('products') \
            .order_by('-created_at')
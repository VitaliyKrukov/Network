import django_filters
from .models import NetworkNode


class NetworkNodeFilter(django_filters.FilterSet):
    country = django_filters.CharFilter(
        field_name='country',
        lookup_expr='iexact',
        label='Страна'
    )

    city = django_filters.CharFilter(
        field_name='city',
        lookup_expr='icontains',
        label='Город'
    )

    node_type = django_filters.ChoiceFilter(
        choices=NetworkNode.NodeType.choices,
        label='Тип звена'
    )

    min_debt = django_filters.NumberFilter(
        field_name='debt',
        lookup_expr='gte',
        label='Минимальная задолженность'
    )

    max_debt = django_filters.NumberFilter(
        field_name='debt',
        lookup_expr='lte',
        label='Максимальная задолженность'
    )

    class Meta:
        model = NetworkNode
        fields = ['country', 'city', 'node_type']
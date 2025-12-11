from rest_framework import serializers
from .models import Product, NetworkNode

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'


class NetworkNodeSerializer(serializers.ModelSerializer):
    hierarchy_level = serializers.IntegerField(read_only=True)
    supplier_name = serializers.CharField(source='supplier.name', read_only=True)

    class Meta:
        model = NetworkNode
        fields = [
            'id', 'name', 'node_type', 'email', 'country', 'city',
            'street', 'house_number', 'products', 'supplier', 'supplier_name',
            'debt', 'created_at', 'hierarchy_level'
        ]
        read_only_fields = ['debt']  # Запрет обновления через API
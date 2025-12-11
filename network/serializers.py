from rest_framework import serializers

from .models import NetworkNode, Product


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = "__all__"


class NetworkNodeSerializer(serializers.ModelSerializer):
    # Computed fields
    hierarchy_level = serializers.IntegerField(read_only=True)
    supplier_name = serializers.CharField(source="supplier.name", read_only=True)

    # Related fields
    products_info = ProductSerializer(source="products", many=True, read_only=True)

    class Meta:
        model = NetworkNode
        fields = [
            "id",
            "name",
            "node_type",
            "email",
            "country",
            "city",
            "street",
            "house_number",
            "products",
            "products_info",
            "supplier",
            "supplier_name",
            "debt",
            "created_at",
            "hierarchy_level",
        ]
        read_only_fields = ["debt", "created_at", "hierarchy_level"]

    def validate(self, data):
        """Базовая валидация"""
        supplier = data.get("supplier")

        if supplier and supplier.id == self.instance.id if self.instance else False:
            raise serializers.ValidationError(
                {"supplier": "Объект не может быть своим поставщиком"}
            )

        return data

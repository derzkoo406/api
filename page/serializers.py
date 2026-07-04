from rest_framework import serializers
from .models import Product

class ProductListSerializers(serializers.ModelSerializer):
    class Meta:
        model=Product
        fields=[
            'id',
            'title',
            'quantity',
            'scale'
        ]

class ProductCreateSerializers(serializers.ModelSerializer):
    class Meta:
        model=Product
        fields=[
            'title',
            'price',
            'quantity',
            'scale'
        ]

from rest_framework import serializers
from .models import Product
class ProductSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    title = serializers.CharField(max_length=300)
    price = serializers.IntegerField(min_value=0)
    quantity = serializers.IntegerField(min_value=0)
    scale = serializers.CharField(max_length=10)
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)
    def create(self, validated_data):
        return Product.objects.create(**validated_data)

    def update(self, instance, validated_data):
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
            instance.save()
        return instance
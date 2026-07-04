from django.db import models

# Create your models here.
class Product(models.Model):
    title=models.CharField(max_length=300)
    price=models.IntegerField()
    quantity=models.IntegerField()
    scale=models.CharField(max_length=10)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
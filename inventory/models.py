from django.db import models


class Product(models.Model):
    sku = models.CharField('Product ID', max_length=30, unique=True)
    name = models.CharField('Product Name', max_length=120)
    category = models.CharField(max_length=60, default='General')
    price = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    quantity = models.PositiveIntegerField(default=0)
    description = models.TextField(blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.sku} - {self.name}'

    @property
    def status(self):
        if self.quantity == 0:
            return 'out'
        if self.quantity <= 10:
            return 'low'
        return 'ok'

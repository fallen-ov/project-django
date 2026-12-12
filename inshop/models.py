from django.db import models
from django.contrib.auth.models import User
from django.core.validators import RegexValidator

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Назва категорії")

    def __str__(self):
        return self.name


class Product(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="products",
        verbose_name="Категорія"
    )
    name = models.CharField(max_length=200, verbose_name="Назва товару")
    description = models.TextField(max_length=999 ,blank=True, verbose_name="Опис")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Ціна")
    stock = models.PositiveIntegerField(default=0, verbose_name="Кількість")
    image = models.ImageField(upload_to='products/',blank=True,null=True,verbose_name="Зображення")
    specs = models.JSONField(default=dict, blank=True, verbose_name="Характеристики")

    def __str__(self):
        return self.name




class ProductImage(models.Model):
  product = models.ForeignKey(
      Product, on_delete=models.CASCADE, related_name='images'
  )
  image = models.ImageField(upload_to='products/gallery/')

class Order(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="Замовлення",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    is_paid = models.BooleanField(default=False)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)



class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)


class ShippingAddress(models.Model):
    order = models.OneToOneField(Order, on_delete=models.CASCADE, related_name='shipping_address')
    full_name = models.CharField(max_length=100)
    phone = models.CharField(
        max_length=16,
        validators=[RegexValidator(r'^\+?\d{10,15}$', 'Введіть коректний номер (10–15 цифр).')]
    )
    email = models.EmailField(max_length=254)
    city = models.CharField(max_length=300)
    address = models.CharField(max_length=300)
    postal_code = models.CharField(
        max_length=12,
        blank=True,
        default='',
        validators=[RegexValidator(r'^\d{5,12}$', 'Індекс має містити тільки цифри.')]
    )
    country = models.CharField(max_length=50)

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True)
    address = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"Профіль: {self.user.username}"
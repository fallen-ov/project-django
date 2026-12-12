import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'shop_project.settings')
django.setup()

from inshop.models import Product

# Карта відповідності: категорія -> файл у media/products/
CATEGORY_IMAGES = {
    'Відеокарти': 'products/gpu.png',
    'Процесори': 'products/cpu.png',
    'Материнські плати': 'products/motherboard.png',
    "Оперативна пам'ять": 'products/ram.png',
    'Накопичувачі SSD': 'products/ssd.png',
    'Охолодження': 'products/cooler.png',
    'Блоки живлення': 'products/psu.png',
    'Периферія та монітори': 'products/peripheral.png',
}

products = Product.objects.select_related('category').all()
updated_products = []

for product in products:
    cat_name = product.category.name if product.category else None
    image_path = CATEGORY_IMAGES.get(cat_name, 'products/gpu.png')

    product.image = image_path
    updated_products.append(product)

# Оновлюємо всі 1500 записів одним швидким запитом
Product.objects.bulk_update(updated_products, ['image'], batch_size=500)
print(f"Готово! Оновлено фотографії для {len(updated_products)} товарів.")
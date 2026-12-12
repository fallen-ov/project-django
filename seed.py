import os
import random
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'shop_project.settings')
django.setup()

from inshop.models import Product

COMPONENTS = {
    'Відеокарти': [
        {
            'name': 'NVIDIA GeForce RTX 3050 8GB',
            'specs': {
                'Відеопам\'ять': '8GB GDDR6',
                'Шина пам\'яті': '128-bit',
                'CUDA ядра': '2560',
                'TDP': '130W',
                'Інтерфейс': 'PCIe 4.0 x8',
                'Виходи': 'DisplayPort 1.4a, HDMI 2.1',
            },
        },
        {
            'name': 'NVIDIA GeForce RTX 4060 8GB',
            'specs': {
                'Відеопам\'ять': '8GB GDDR6',
                'Шина пам\'яті': '128-bit',
                'CUDA ядра': '3072',
                'Технології': 'DLSS 3 Frame Gen',
                'TDP': '115W',
                'Інтерфейс': 'PCIe 4.0 x8',
            },
        },
        {
            'name': 'NVIDIA GeForce RTX 4070 Super 12GB',
            'specs': {
                'Відеопам\'ять': '12GB GDDR6X',
                'Шина пам\'яті': '192-bit',
                'CUDA ядра': '7168',
                'Технології': 'DLSS 3.5',
                'TDP': '220W',
                'Живлення': '16-pin 12VHPWR',
            },
        },
        {
            'name': 'NVIDIA GeForce RTX 5060 8GB',
            'specs': {
                'Відеопам\'ять': '8GB GDDR7',
                'Архітектура': 'Blackwell',
                'Інтерфейс': 'PCIe 5.0',
                'TDP': '125W',
                'Виходи': 'DisplayPort 2.1, HDMI 2.1',
            },
        },
        {
            'name': 'AMD Radeon RX 7600 8GB',
            'specs': {
                'Відеопам\'ять': '8GB GDDR6',
                'Шина пам\'яті': '128-bit',
                'Потокові процесори': '2048',
                'TDP': '165W',
                'Інтерфейс': 'PCIe 4.0 x8',
            },
        },
        {
            'name': 'AMD Radeon RX 7800 XT 16GB',
            'specs': {
                'Відеопам\'ять': '16GB GDDR6',
                'Шина пам\'яті': '256-bit',
                'Архітектура': 'RDNA 3',
                'Ядра': '3840',
                'Infinity Cache': '64MB',
                'TDP': '263W',
            },
        },
    ],
    'Процесори': [
        {
            'name': 'AMD Ryzen 5 5600',
            'specs': {
                'Ядра / Потоки': '6 / 12',
                'Частота': '3.5 - 4.4 GHz',
                'Сокет': 'AM4',
                'Кеш L3': '32MB',
                'TDP': '65W',
                'Техпроцес': '7nm',
            },
        },
        {
            'name': 'AMD Ryzen 5 7600X',
            'specs': {
                'Ядра / Потоки': '6 / 12',
                'Частота': '4.7 - 5.3 GHz',
                'Сокет': 'AM5',
                'Кеш L3': '32MB',
                'TDP': '105W',
                'Підтримка пам\'яті': 'DDR5',
            },
        },
        {
            'name': 'AMD Ryzen 7 7800X3D',
            'specs': {
                'Ядра / Потоки': '8 / 16',
                'Частота': '4.2 - 5.0 GHz',
                'Сокет': 'AM5',
                'Кеш L3': '96MB (3D V-Cache)',
                'TDP': '120W',
            },
        },
        {
            'name': 'Intel Core i5-12400F',
            'specs': {
                'Ядра / Потоки': '6 / 12',
                'Частота': '2.5 - 4.4 GHz',
                'Сокет': 'LGA1700',
                'Кеш L3': '18MB',
                'TDP': '65W',
                'Вбудована графіка': 'Немає',
            },
        },
        {
            'name': 'Intel Core i5-14600KF',
            'specs': {
                'Ядра / Потоки': '14 (6P + 8E) / 20',
                'Частота': 'до 5.3 GHz',
                'Сокет': 'LGA1700',
                'Кеш L3': '24MB',
                'TDP': '125W',
            },
        },
    ],
    'Материнські плати': [
        {
            'name': 'MSI B650 GAMING PLUS WIFI',
            'specs': {
                'Сокет': 'AM5',
                'Форм-фактор': 'ATX',
                'Пам\'ять': 'DDR5 до 7200+ MHz',
                'Слоти M.2': '2x PCIe 4.0',
                'Мережа': 'Wi-Fi 6E, 2.5G LAN',
                'Живлення VRM': '12+2+1 фаз',
            },
        },
        {
            'name': 'ASUS TUF GAMING B650-PLUS',
            'specs': {
                'Сокет': 'AM5',
                'Форм-фактор': 'ATX',
                'Слоти M.2': 'PCIe 5.0 M.2',
                'USB': 'USB 3.2 Gen 2x2 Type-C',
                'Підсвітка': 'Aura Sync',
                'Живлення VRM': '12+2 DrMOS',
            },
        },
        {
            'name': 'Gigabyte B650 AORUS ELITE AX',
            'specs': {
                'Сокет': 'AM5',
                'Форм-фактор': 'ATX',
                'Слоти M.2': '3x M.2',
                'Мережа': 'Wi-Fi 6E, 2.5G LAN',
                'Живлення VRM': '14+2+1 VRM',
                'Особливості': 'Q-Flash Plus',
            },
        },
        {
            'name': 'ASRock B550M Pro4',
            'specs': {
                'Сокет': 'AM4',
                'Форм-фактор': 'Micro-ATX',
                'Пам\'ять': '4x DDR4 до 4733 MHz',
                'Слоти M.2': '2x M.2',
                'Живлення VRM': '8 Power Phase',
            },
        },
    ],
    'Оперативна пам\'ять': [
        {
            'name': '16GB (2x8GB) DDR4-3200 Kingston Fury Beast',
            'specs': {
                'Обсяг': '16GB (2x8GB)',
                'Тип': 'DDR4',
                'Частота': '3200 MT/s',
                'Таймінги': 'CL16-18-18',
                'Напруга': '1.35V',
                'Профілі': 'Intel XMP 2.0',
            },
        },
        {
            'name': '32GB (2x16GB) DDR5-6000 Lexar Thor RGB Black',
            'specs': {
                'Обсяг': '32GB (2x16GB)',
                'Тип': 'DDR5',
                'Частота': '6000 MT/s',
                'Таймінги': 'CL32-38-38-96',
                'Профілі': 'AMD EXPO, Intel XMP 3.0',
            },
        },
        {
            'name': '32GB (2x16GB) DDR5-6000 Corsair Vengeance',
            'specs': {
                'Обсяг': '32GB (2x16GB)',
                'Тип': 'DDR5',
                'Частота': '6000 MT/s',
                'Таймінги': 'CL30-36-36-76',
                'Охолодження': 'Низькопрофільні радіатори',
            },
        },
        {
            'name': '64GB (2x32GB) DDR5-6400 Kingston Fury Renegade',
            'specs': {
                'Обсяг': '64GB (2x32GB)',
                'Тип': 'DDR5',
                'Частота': '6400 MT/s',
                'Таймінги': 'CL32',
                'Особливості': 'Алюмінієві радіатори, On-die ECC',
            },
        },
    ],
    'Накопичувачі SSD': [
        {
            'name': '500GB Kingston NV2 M.2 NVMe',
            'specs': {
                'Обсяг': '500GB',
                'Форм-фактор': 'M.2 2280',
                'Інтерфейс': 'PCIe 4.0 x4',
                'Читання': 'до 3500 MB/s',
                'Запис': 'до 2100 MB/s',
            },
        },
        {
            'name': '1TB MSI Spatium M452 M.2 NVMe',
            'specs': {
                'Обсяг': '1TB',
                'Форм-фактор': 'M.2 2280',
                'Інтерфейс': 'PCIe 4.0 x4',
                'Читання': 'до 5000 MB/s',
                'Запис': 'до 4500 MB/s',
                'Ресурс TBW': '600 TBW',
            },
        },
        {
            'name': '1TB Samsung 980 PRO M.2 NVMe',
            'specs': {
                'Обсяг': '1TB',
                'Форм-фактор': 'M.2 2280',
                'Інтерфейс': 'PCIe 4.0 x4',
                'DRAM кеш': '1GB LPDDR4',
                'Читання': 'до 7000 MB/s',
                'Контролер': 'Samsung Elpis',
            },
        },
    ],
    'Охолодження': [
        {
            'name': 'DeepCool AK400 Digital',
            'specs': {
                'Тип': 'Баштовий кулер',
                'Теплотрубки': '4 шт.',
                'Вентилятор': '120mm PWM',
                'Особливості': 'Цифровий LED-екран статусу',
            },
        },
        {
            'name': 'Thermalright Peerless Assassin 120 SE',
            'specs': {
                'Тип': 'Двосекційна башта',
                'Теплотрубки': '6x 6mm',
                'Вентилятори': '2x 120mm',
                'Розсіювання TDP': 'до 245W',
            },
        },
        {
            'name': 'Thermalright Frozen Prism 360 Black AIO',
            'specs': {
                'Тип': 'СРО (рідинне охолодження)',
                'Радіатор': '360мм',
                'Вентилятори': '3x TL-E12-S 120mm',
                'Помпа': '3300 RPM',
            },
        },
    ],
    'Блоки живлення': [
        {
            'name': 'DeepCool PK600D 600W',
            'specs': {
                'Потужність': '600W',
                'Сертифікат': '80 PLUS Bronze',
                'Топологія': 'DC-DC перетворювач',
                'Вентилятор': '120mm',
            },
        },
        {
            'name': 'DeepCool GamerStorm PF750X 750W',
            'specs': {
                'Потужність': '750W',
                'Стандарт': 'ATX 3.0',
                'Кабель GPU': '12V-2x6 (для RTX 40/50)',
                'Кабелі': 'Flat Black',
            },
        },
        {
            'name': 'Chieftec Polaris 850W Gold',
            'specs': {
                'Потужність': '850W',
                'Сертифікат': '80 PLUS Gold',
                'Модульність': 'Повністю модульний',
                'Конденсатори': 'Японські',
            },
        },
    ],
    'Периферія та монітори': [
        {
            'name': 'Монітор 24.5" AOC Gaming 240Hz Fast IPS',
            'specs': {
                'Діагональ': '24.5"',
                'Роздільна здатність': '1920x1080 (FHD)',
                'Частота': '240Hz',
                'Матриця': 'Fast IPS',
                'Відгук': '0.5ms MPRT',
                'Синхронізація': 'FreeSync Premium',
            },
        },
        {
            'name': 'Миша Attack Shark R3 Wireless',
            'specs': {
                'Сенсор': 'PixArt PAW3395 (до 26000 DPI)',
                'Вага': '46 г',
                'Підключення': '2.4G / Bluetooth / Type-C',
                'Корпус': 'Магнієвий сплав',
            },
        },
        {
            'name': 'Клавіатура AULA F75 Wireless Grey/Black',
            'specs': {
                'Формат': '75%',
                'Світчі': 'TTC Crescent (механічні)',
                'Конструкція': 'Gasket Mount, 5 шарів шумоізоляції',
                'Підсвітка': 'RGB',
            },
        },
        {
            'name': 'Клавіатура AULA Hero 68 HE Air Hall Effect',
            'specs': {
                'Світчі': 'Магнітні світчі Холла',
                'Технологія': 'Rapid Trigger (0.02мм)',
                'Особливості': 'Налаштування точки спрацьовування',
            },
        },
        {
            'name': 'Навушники Logitech G435 Lightspeed',
            'specs': {
                'Підключення': 'Lightspeed 2.4G + Bluetooth',
                'Вага': '165 г',
                'Мікрофон': 'Подвійний вбудований',
            },
        },
    ],
}

BRANDS = [
    'MSI', 'ASUS', 'Gigabyte', 'Palit', 'Sapphire', 'DeepCool', 'Chieftec',
    'Kingston', 'Corsair', 'Thermalright', 'AOC', 'AULA', 'Logitech',
    'NVIDIA', 'AMD', 'Intel', 'ASRock', 'Lexar', 'Samsung', 'Attack Shark',
]


def find_specs_for_product(product):
    name_lower = product.name.lower()
    cat_name = product.category.name if product.category else 'Комплектуючі'

    for items in COMPONENTS.values():
        for item in items:
            if item['name'].lower() in name_lower:
                return item['specs'].copy()

    if cat_name in COMPONENTS:
        return random.choice(COMPONENTS[cat_name])['specs'].copy()

    return {
        'Категорія': cat_name,
        'Сумісність': 'Сучасні ігрові та робочі ПК',
    }


def detect_brand(name):
    name_lower = name.lower()
    for brand in BRANDS:
        if brand.lower() in name_lower:
            return brand
    return 'RigForge'


products = list(Product.objects.select_related('category').all())
print(f"Знайдено товарів у базі: {len(products)}")

for product in products:
    cat_name = product.category.name if product.category else 'Комплектуючі'
    brand = detect_brand(product.name)
    specs = find_specs_for_product(product)

    specs['Виробник'] = brand
    specs['Стан'] = 'Новий'
    specs['Гарантія'] = '24–36 міс.'

    specs_summary = ', '.join(f"{k}: {v}" for k, v in list(specs.items())[:4])

    product.specs = specs
    product.description = (
        f"Оригінальний товар інтернет-магазину RigForge — {product.name}.\n\n"
        f"Категорія: {cat_name}. Виробник: {brand}.\n"
        f"Ключові параметри: {specs_summary}.\n\n"
        f"Стан: новий, у заводській упаковці. Офіційна гарантія 24–36 міс. "
        f"Підходить для сучасних ігрових та робочих збірок."
    )[:999]

Product.objects.bulk_update(products, ['description', 'specs'], batch_size=500)
print(f"Готово! Оновлено опис і характеристики для {len(products)} товарів.")
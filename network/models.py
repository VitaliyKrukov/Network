from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=255, verbose_name='Название')
    model = models.CharField(max_length=255, verbose_name='Модель')
    release_date = models.DateField(verbose_name='Дата выхода на рынок')

    def __str__(self):
        return f"{self.name} ({self.model})"

    class Meta:
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукты'


class NetworkNode(models.Model):
    NODE_TYPES = [
        ('factory', 'Завод'),
        ('retail', 'Розничная сеть'),
        ('entrepreneur', 'Индивидуальный предприниматель'),
    ]

    name = models.CharField(max_length=255, verbose_name='Название')
    node_type = models.CharField(max_length=20, choices=NODE_TYPES, verbose_name='Тип звена')

    # Контакты
    email = models.EmailField(verbose_name='Email')
    country = models.CharField(max_length=100, verbose_name='Страна')
    city = models.CharField(max_length=100, verbose_name='Город')
    street = models.CharField(max_length=255, verbose_name='Улица')
    house_number = models.CharField(max_length=20, verbose_name='Номер дома')

    # Продукты (ManyToMany связь)
    products = models.ManyToManyField(Product, verbose_name='Продукты')

    # Поставщик (ссылка на другого NetworkNode)
    supplier = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name='Поставщик'
    )

    # Задолженность
    debt = models.DecimalField(
        max_digits=15,
        decimal_places=2,
        default=0,
        verbose_name='Задолженность перед поставщиком'
    )

    # Время создания
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Время создания')

    # Уровень иерархии (будет вычисляться)
    @property
    def hierarchy_level(self):
        if self.supplier is None:
            return 0
        return self.supplier.hierarchy_level + 1

    def __str__(self):
        return f"{self.name} ({self.get_node_type_display()})"

    class Meta:
        verbose_name = 'Звено сети'
        verbose_name_plural = 'Звенья сети'
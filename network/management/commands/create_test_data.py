from django.core.management.base import BaseCommand
from network.models import Product, NetworkNode
from datetime import date


class Command(BaseCommand):
    help = 'Create test data for the network'

    def handle(self, *args, **kwargs):
        # Создаем продукты
        product1 = Product.objects.create(
            name='Смартфон',
            model='Galaxy S21',
            release_date=date(2021, 1, 29)
        )

        product2 = Product.objects.create(
            name='Ноутбук',
            model='MacBook Pro M1',
            release_date=date(2020, 11, 10)
        )

        # Создаем завод (уровень 0)
        factory = NetworkNode.objects.create(
            name='Завод Электроники',
            node_type='factory',
            email='factory@example.com',
            country='Россия',
            city='Москва',
            street='Ленина',
            house_number='10',
        )
        factory.products.set([product1, product2])

        # Создаем розничную сеть (уровень 1)
        retail = NetworkNode.objects.create(
            name='Сеть магазинов "Электрон"',
            node_type='retail',
            email='retail@example.com',
            country='Россия',
            city='Санкт-Петербург',
            street='Невский',
            house_number='25',
            supplier=factory,
            debt=150000.50
        )
        retail.products.set([product1])

        self.stdout.write(self.style.SUCCESS('Test data created successfully'))
from django.core.exceptions import ValidationError
from django.db import models
from django.utils.translation import gettext_lazy as _


class Product(models.Model):
    name = models.CharField(_("Название"), max_length=255)
    model = models.CharField(_("Модель"), max_length=255)
    release_date = models.DateField(_("Дата выхода на рынок"))

    class Meta:
        verbose_name = _("Продукт")
        verbose_name_plural = _("Продукты")
        ordering = ["name"]

    def __str__(self):
        return f"{self.name} - {self.model}"


class NetworkNode(models.Model):
    class NodeType(models.TextChoices):
        FACTORY = "factory", _("Завод")
        RETAIL = "retail", _("Розничная сеть")
        ENTREPRENEUR = "entrepreneur", _("Индивидуальный предприниматель")

    # Основная информация
    name = models.CharField(_("Название"), max_length=255)
    node_type = models.CharField(
        _("Тип звена"), max_length=20, choices=NodeType.choices
    )

    # Контакты
    email = models.EmailField(_("Email"))
    country = models.CharField(_("Страна"), max_length=100)
    city = models.CharField(_("Город"), max_length=100)
    street = models.CharField(_("Улица"), max_length=255)
    house_number = models.CharField(_("Номер дома"), max_length=20)

    # Связи
    products = models.ManyToManyField(Product, verbose_name=_("Продукты"))
    supplier = models.ForeignKey(
        "self",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name=_("Поставщик"),
        related_name="subordinates",
    )

    # Финансы
    debt = models.DecimalField(
        _("Задолженность перед поставщиком"), max_digits=15, decimal_places=2, default=0
    )

    # Метаданные
    created_at = models.DateTimeField(_("Время создания"), auto_now_add=True)

    class Meta:
        verbose_name = _("Звено сети")
        verbose_name_plural = _("Звенья сети")
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["city"]),
            models.Index(fields=["country"]),
        ]

    def __str__(self):
        return f"{self.name} ({self.get_node_type_display()})"

    @property
    def hierarchy_level(self):
        """Вычисляет уровень в иерархии"""
        if not self.supplier:
            return 0
        return self.supplier.hierarchy_level + 1

    def clean(self):
        """Валидация при сохранении"""
        self._validate_supplier_chain()

    def _validate_supplier_chain(self):
        """Проверка цепи поставщиков на циклические ссылки"""
        if not self.supplier:
            return

        # Проверка на ссылку на себя
        if self.supplier.id == self.id:
            raise ValidationError(_("Объект не может быть своим поставщиком"))

        # Проверка на циклические ссылки
        visited = {self.id}
        current = self.supplier

        while current:
            if current.id in visited:
                raise ValidationError(
                    _("Обнаружена циклическая ссылка в цепочке поставщиков")
                )
            visited.add(current.id)
            current = current.supplier

    def save(self, *args, **kwargs):
        """Переопределение save с валидацией"""
        self.full_clean()
        super().save(*args, **kwargs)

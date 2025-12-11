from django.contrib import admin
from django.utils.html import format_html
from .models import Product, NetworkNode


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'model', 'release_date')
    list_filter = ('release_date',)
    search_fields = ('name', 'model')
    ordering = ('name',)


@admin.register(NetworkNode)
class NetworkNodeAdmin(admin.ModelAdmin):
    # Отображение в списке
    list_display = ('name', 'node_type', 'city', 'debt_display', 'supplier_link')
    list_filter = ('city', 'country', 'node_type')
    search_fields = ('name', 'email', 'city')
    list_per_page = 20

    # Форма редактирования
    fieldsets = (
        ('Основная информация', {
            'fields': ('name', 'node_type', 'supplier')
        }),
        ('Контактная информация', {
            'fields': ('email', 'country', 'city', 'street', 'house_number')
        }),
        ('Продукты', {
            'fields': ('products',)
        }),
        ('Финансы', {
            'fields': ('debt',)
        }),
        ('Системная информация', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )

    # Фильтры в queryset
    def get_queryset(self, request):
        qs = super().get_queryset(request)

        # Фильтр по городу из GET параметра
        city_filter = request.GET.get('city')
        if city_filter:
            qs = qs.filter(city__icontains=city_filter)

        return qs.select_related('supplier')

    # Кастомные методы отображения
    def debt_display(self, obj):
        """Форматирование отображения задолженности"""
        return f"{obj.debt:,.2f} ₽"

    debt_display.short_description = 'Задолженность'
    debt_display.admin_order_field = 'debt'

    def supplier_link(self, obj):
        """Ссылка на поставщика"""
        if obj.supplier:
            url = f"/admin/network/networknode/{obj.supplier.id}/change/"
            return format_html('<a href="{}">{}</a>', url, obj.supplier.name)
        return "—"

    supplier_link.short_description = 'Поставщик'

    # Admin actions
    actions = ['clear_debt']

    def clear_debt(self, request, queryset):
        """Очистка задолженности у выбранных объектов"""
        updated = queryset.update(debt=0)
        self.message_user(
            request,
            f'Задолженность очищена у {updated} объектов'
        )

    clear_debt.short_description = 'Очистить задолженность'

    # Только для чтения поля
    readonly_fields = ('created_at',)
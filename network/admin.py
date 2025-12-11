from django.contrib import admin
from .models import Product, NetworkNode
from django.utils.html import format_html


class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'model', 'release_date')
    search_fields = ('name', 'model')


class NetworkNodeAdmin(admin.ModelAdmin):
    list_display = ('name', 'node_type', 'email', 'city', 'debt', 'created_at', 'supplier_link')
    list_filter = ('city', 'country', 'node_type')
    search_fields = ('name', 'email', 'city')
    actions = ['clear_debt']

    # Фильтр по городу
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        city_filter = request.GET.get('city')
        if city_filter:
            qs = qs.filter(city=city_filter)
        return qs

    # Ссылка на поставщика
    def supplier_link(self, obj):
        if obj.supplier:
            return format_html('<a href="/admin/network/networknode/{}/change/">{}</a>',
                               obj.supplier.id, obj.supplier.name)
        return "Нет поставщика"

    supplier_link.short_description = 'Поставщик'

    # Admin action для очистки задолженности
    def clear_debt(self, request, queryset):
        updated = queryset.update(debt=0)
        self.message_user(request, f'Задолженность очищена для {updated} объектов')

    clear_debt.short_description = 'Очистить задолженность перед поставщиком'

    # Запрет редактирования поля debt в админке
    readonly_fields = ('created_at',)


admin.site.register(Product, ProductAdmin)
admin.site.register(NetworkNode, NetworkNodeAdmin)
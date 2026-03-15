from django.contrib import admin
from django.core.exceptions import ValidationError
from .models import Company, Product, Sale, Customer

admin.site.register(Customer)

@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ('title', 'phone', 'addres', 'products_count')

    def has_delete_permission(self, request, obj=None):
        if obj and obj.products_count > 0:
            return False
        return super().has_delete_permission(request, obj)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    fields = ('title', 'company', 'quantity', 'price')
    list_display = ('title', 'company', 'quantity', 'price')

    def get_readonly_fields(self, request, obj=None):
        if obj: 
            return ('company',)
        return ()

    def has_delete_permission(self, request, obj=None):
        if obj and obj.quantity > 0:
            return False
        return super().has_delete_permission(request, obj)

@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = ('customer', 'product', 'count', 'created_at')

    def save_model(self, request, obj, form, change):
        if obj.product.quantity < obj.count:
            raise ValidationError('Not enough products')
        super().save_model(request, obj, form, change)

        obj.product.quantity -= obj.count
        obj.product.save()

    def has_delete_permission(self, request, obj=None): return False
    def has_change_permission(self, request, obj=None): return False
    
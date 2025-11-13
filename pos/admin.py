from django.contrib import admin
from .models import MenuItem, PosOrder, PosOrderItem

@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'price')
    search_fields = ('name',)

class PosOrderItemInline(admin.TabularInline):
    model = PosOrderItem
    extra = 1

@admin.register(PosOrder)
class PosOrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'reservation', 'table_number', 'total', 'created_at')
    inlines = [PosOrderItemInline]
    search_fields = ('table_number', 'reservation__guest__first_name', 'reservation__guest__last_name')

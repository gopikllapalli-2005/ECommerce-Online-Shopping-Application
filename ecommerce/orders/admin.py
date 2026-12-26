from django.contrib import admin
from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0


class OrderAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'user',
        'full_name',
        'phone',
        'total_amount',
        'status',
        'order_date'
    )

    list_filter = ('status', 'order_date')

    search_fields = (
        'full_name',
        'phone',
        'user__username',
        'address'
    )

    inlines = [OrderItemInline]

    readonly_fields = ('order_date',)


admin.site.register(Order, OrderAdmin)
admin.site.site_header = "MyShop Administration"
admin.site.site_title = "MyShop Admin Portal"
admin.site.index_title = "Welcome to MyShop Dashboard"


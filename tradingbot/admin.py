from django.contrib import admin
from .models import TradeLog

@admin.register(TradeLog)
class TradeLogAdmin(admin.ModelAdmin):
    list_display = ('timestamp', 'symbol', 'order_type', 'quantity', 'price', 'is_paper_trade')
    list_filter = ('symbol', 'order_type', 'is_paper_trade')
    search_fields = ('symbol',)
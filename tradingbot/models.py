from django.db import models

class TradeLog(models.Model):
    timestamp = models.DateTimeField(auto_now_add=True)
    symbol = models.CharField(max_length=20)
    order_type = models.CharField(max_length=10)
    quantity = models.FloatField()
    price = models.FloatField()
    is_paper_trade = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.timestamp} - {self.order_type} {self.symbol} @ {self.price}"

# Master switch for the web dashboard toggle
class BotState(models.Model):
    is_running = models.BooleanField(default=False)
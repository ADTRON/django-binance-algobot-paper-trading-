from django.core.management.base import BaseCommand
from binance.client import Client
from tradingbot.models import TradeLog, BotState
import time
import pandas as pd
import sys

class Command(BaseCommand):
    help = 'Runs a continuous PAPER TRADING algorithm that idles when OFFLINE'

    def handle(self, *args, **kwargs):
        client = Client() 
        symbol = "BTCUSDT"
        interval = Client.KLINE_INTERVAL_1MINUTE
        
        in_position = False
        self.stdout.write(self.style.SUCCESS("Paper State: NO POSITION."))
        self.stdout.write("Terminal connected. Waiting for Dashboard commands...")

        while True:
            try:
                # 1. IDLE CHECK: Read the DB to see if you clicked OFFLINE
                state, _ = BotState.objects.get_or_create(id=1)
                state.refresh_from_db()
                if not state.is_running:
                    self.stdout.write(self.style.WARNING("Status: OFFLINE. Standing by..."))
                    time.sleep(5)
                    continue # Skips the rest of the loop and checks the DB again

                # 2. ALGORITHM LOGIC (Only runs if ONLINE)
                klines = client.get_klines(symbol=symbol, interval=interval, limit=50)
                close_prices = [float(candle[4]) for candle in klines]
                df = pd.DataFrame(close_prices, columns=['close'])
                df['sma_20'] = df['close'].rolling(window=20).mean()
                
                current_price = df['close'].iloc[-1]
                current_sma = df['sma_20'].iloc[-1]
                
                self.stdout.write(f"Status: ONLINE | Price: {current_price} | 20 SMA: {current_sma} | In Position: {in_position}")

                # 3. PAPER BUY LOGIC
                if current_price > current_sma and not in_position:
                    self.stdout.write(self.style.SUCCESS("BUY SIGNAL! Executing paper buy..."))
                    
                    TradeLog.objects.create(
                        symbol=symbol,
                        order_type='BUY',
                        quantity=0.001,
                        price=current_price,
                        is_paper_trade=True
                    )
                    in_position = True
                    
                # 4. PAPER SELL LOGIC
                elif current_price < current_sma and in_position:
                    self.stdout.write(self.style.WARNING("SELL SIGNAL! Executing paper sell..."))
                    
                    TradeLog.objects.create(
                        symbol=symbol,
                        order_type='SELL',
                        quantity=0.001,
                        price=current_price,
                        is_paper_trade=True
                    )
                    in_position = False
                    
                time.sleep(10)

            except Exception as e:
                self.stdout.write(self.style.ERROR(f"Error occurred: {e}"))
                time.sleep(10)

from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import TradeLog, BotState
import json

def dashboard(request):
    return render(request, 'tradingbot/dashboard.html')

def api_trades(request):
        trades = TradeLog.objects.all().order_by('timestamp')[:100]
        state, _ = BotState.objects.get_or_create(id=1)
        
        data = {
            'labels': [trade.timestamp.strftime('%H:%M:%S') for trade in trades],
            'prices': [float(trade.price) for trade in trades],
            'quantities': [float(trade.quantity) for trade in trades], # ADD THIS LINE
            'colors': ['green' if trade.order_type == 'BUY' else 'red' for trade in trades],
            'is_running': state.is_running
        }
        return JsonResponse(data)

@csrf_exempt
def toggle_bot(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        action = data.get('action')
        
        # Get the single BotState database row
        state, _ = BotState.objects.get_or_create(id=1)

        # Update the database based on the dashboard switch
        if action == 'start':
            state.is_running = True
        elif action == 'stop':
            state.is_running = False

        state.save()
        return JsonResponse({'status': 'success', 'is_running': state.is_running})
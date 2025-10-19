import asyncio
import httpx
from django.http import JsonResponse

async def http_call_async(request):
    try:
        results = []

        # Simula uma operação assíncrona (exemplo: contagem com delay)
        for num in range(1, 6):
            print(f"Contando... {num}")  # <-- Mostra a contagem no terminal
            await asyncio.sleep(1)
            results.append(num)

        # Faz uma requisição HTTP assíncrona
        async with httpx.AsyncClient() as client:
            r = await client.get("https://httpbin.org/")
            print(f"Status externo: {r.status_code}")  # <-- Mostra o status no terminal
            results.append(f"Status externo: {r.status_code}")

        # Retorna resposta 200 OK
        return JsonResponse({"success": True, "data": results}, status=200)

    except Exception as e:
        # Retorna resposta 500 Internal Server Error
        print(f"Erro: {e}")  # <-- Mostra erro no terminal também
        return JsonResponse({"success": False, "error": str(e)}, status=500)


from fastapi import Request, Response
from fastapi.responses import JSONResponse
import time
import logging
from typing import Callable

logger = logging.getLogger(__name__)

class RateLimitMiddleware:
    def __init__(self, calls: int = 100, period: int = 60):
        self.calls = calls
        self.period = period
        self.clients = {}

    async def __call__(self, request: Request, call_next: Callable) -> Response:
        client_ip = request.client.host
        current_time = time.time()
        
        if client_ip not in self.clients:
            self.clients[client_ip] = {"calls": 1, "reset_time": current_time + self.period}
        else:
            client_data = self.clients[client_ip]
            if current_time > client_data["reset_time"]:
                client_data["calls"] = 1
                client_data["reset_time"] = current_time + self.period
            else:
                client_data["calls"] += 1
                
            if client_data["calls"] > self.calls:
                return JSONResponse(
                    status_code=429,
                    content={"detail": "Rate limit exceeded"}
                )
        
        response = await call_next(request)
        return response
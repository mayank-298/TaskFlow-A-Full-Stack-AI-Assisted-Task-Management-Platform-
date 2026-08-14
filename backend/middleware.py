import time

from fastapi import Request


async def log_requests(request: Request, call_next):
    print("Middleware Working")
    start_time = time.time()

    response = await call_next(request)

    process_time = (time.time() - start_time) * 1000

    print(
        f"{request.method} {request.url.path} - {process_time:.2f} ms"
    )

    return response
from fastapi.responses import JSONResponse
from base64 import b64decode


async def auth_middleware(request, call_next):

    # ⭐ Allow Swagger & OpenAPI without auth
    if request.url.path in ["/docs", "/openapi.json", "/redoc"]:
        return await call_next(request)

    auth_header = request.headers.get("Authorization")

    if not auth_header or not auth_header.startswith("Basic "):
        return JSONResponse(status_code=401, content={"detail": "Unauthorized"})

    try:
        encoded = auth_header.split(" ")[1]
        decoded = b64decode(encoded).decode("utf-8")
        username, password = decoded.split(":")

        # ⭐ Hardcoded user for assignment
        if username != "admin" or password != "password":
            return JSONResponse(status_code=401, content={"detail": "Unauthorized"})

        request.state.user = username

    except:
        return JSONResponse(status_code=401, content={"detail": "Unauthorized"})

    response = await call_next(request)
    return response

from a2wsgi import ASGIMiddleware
from main import app

# Wrap the FastAPI ASGI application to be compatible with PythonAnywhere's WSGI server
application = ASGIMiddleware(app)

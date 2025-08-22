import uuid
from contextlib import contextmanager

def gen_trace_id():
    return str(uuid.uuid4())

@contextmanager
def custom_span(name: str):
    print(f"[TRACE] Entering span: {name}")
    yield
    print(f"[TRACE] Exiting span: {name}")

def trace(func):
    async def wrapper(*args, **kwargs):
        print(f"[TRACE] Calling {func.__name__}")
        return await func(*args, **kwargs)
    return wrapper

def log(filename=None):
    """Декоратор логирует результат выполнения функции: ok или error с входными параметрами."""
    def decorator(func):
        def wrapper(*args, **kwargs):
            try:
                result = func(*args, **kwargs)
            except Exception as e:
                message = (f"{func.__name__} error: {type(e).__name__}. "
                           f"Inputs: {args}, {kwargs}")
                if filename:
                    with open(filename, 'a', encoding='utf-8') as f:
                        f.write(message + '\n')
                else:
                    print(message)
                raise
            else:
                message = f"{func.__name__} ok"
                if filename:
                    with open(filename, 'a', encoding='utf-8') as f:
                        f.write(message + '\n')
                else:
                    print(message)
                return result
        return wrapper
    return decorator


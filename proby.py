def dekorator(funkcja):
    def wrapper(*args, **kwargs):
        print("Wywoływanie:", funkcja.__name__)
        return funkcja(*args, **kwargs)
    return wrapper

@dekorator
def dodaj(x, y):
    return x + y

print(dodaj(3, 4))



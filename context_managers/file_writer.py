class FileWriter:
    def __init__(self, path):
        self.path = path

    def __enter__(self):
        self.f = open(self.path, 'w')
        return self.f

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.f.close()
        # print(exc_type)
        # print(exc_val)

        if exc_type is not None:
            print(f"Błąd podczas zapisu: {exc_val}")

with FileWriter('test.txt') as w:
    w.write('test')
    #1 / 0



class Signal:
    def __init__(self, *types):
        self.defs = []

    def connect(self, func):
        self.defs.append(func)

    def emit(self, *args):
        for func in self.defs:
            func(*args)

    def disconnect(self, func):
        self.defs.remove(func)
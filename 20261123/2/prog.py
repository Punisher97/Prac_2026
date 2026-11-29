class Num:
    def __set_name__(self, owner, name):
        self.key = name

    def __get__(self, instance, owner=None):
        if instance is None:
            return self
        return vars(instance).get(self.key, 0)

    def __set__(self, instance, value):
        try:
            number = value.real
        except AttributeError:
            number = len(value)
        vars(instance)[self.key] = number


if __name__ == "__main__":
    import sys
    exec(sys.stdin.read())

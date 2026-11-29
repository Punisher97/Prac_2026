class Vowel:
    __slots__ = tuple("aeiouy")
    answer = 42

    def __init__(self, **values):
        for letter, value in values.items():
            setattr(self, letter, value)

    def __str__(self):
        return ", ".join(f"{letter}: {getattr(self, letter)}"
                         for letter in self.__slots__ if hasattr(self, letter))

    @property
    def full(self):
        return all(hasattr(self, letter) for letter in self.__slots__)

    @full.setter
    def full(self, value):
        pass


if __name__ == "__main__":
    import sys
    exec(sys.stdin.read())

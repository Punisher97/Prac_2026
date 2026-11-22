class Undead(Exception):
    pass


class Skeleton(Undead):
    pass


class Zombie(Undead):
    pass


class Ghoul(Undead):
    pass


def necro(a):
    kinds = Skeleton, Zombie, Ghoul
    raise kinds[a % 3]


if __name__ == "__main__":
    from ast import literal_eval
    x, y = literal_eval(input())
    for value in range(x, y):
        try:
            necro(value)
        except Skeleton:
            print("Skeleton")
        except Zombie:
            print("Zombie")
        except Undead:
            print("Generic Undead")

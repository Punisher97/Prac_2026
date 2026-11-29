def objcount(cls):
    init = cls.__init__
    finalize = getattr(cls, "__del__", None)
    live = set()
    cls.counter = 0

    def counted_init(self, *args, **kwargs):
        init(self, *args, **kwargs)
        if id(self) not in live:
            live.add(id(self))
            cls.counter += 1

    def counted_del(self):
        if id(self) in live:
            live.remove(id(self))
            cls.counter -= 1
        if finalize is not None:
            finalize(self)

    cls.__init__ = counted_init
    cls.__del__ = counted_del
    return cls


if __name__ == "__main__":
    import sys
    exec(sys.stdin.read())

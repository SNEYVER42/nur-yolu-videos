"""Stil kaydı: @sty('Ad', post=fn, setup=fn) ile STYLES listesine ekler."""


def maker(lst):
    def sty(name, post=None, setup=None):
        def d(fn):
            lst.append((name, setup or (lambda: {}), fn, post))
            return fn
        return d
    return sty

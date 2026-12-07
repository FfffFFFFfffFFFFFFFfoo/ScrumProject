from collections.abc import Callable

type Provider[T] = Callable[[], T]

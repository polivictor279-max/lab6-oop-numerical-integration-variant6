"""Головний модуль запуску чисельного інтегрування."""

import math

from integrators import (
    RectangleIntegrator,
    SimpsonIntegrator,
    TrapezoidIntegrator,
)


def target_function(x):
    """Підінтегральна функція згідно з індивідуальним варіантом."""
    return math.cos(x ** 2)


def main():
    """Точка входу програми."""
    
    limits = {'a': 0, 'b': 1}
    eps = 0.00003

    methods = [
        RectangleIntegrator.from_dict(target_function, limits), 
        TrapezoidIntegrator.from_dict(target_function, limits),
        SimpsonIntegrator.from_dict(target_function, limits)
        ]
    
    for method in methods:
        print(method)
        method.adaptive_integrate(eps, log_printing=True)


if __name__ == "__main__":
    main()

"""Головний модуль запуску чисельного інтегрування."""

import math

from integrators import (
    RectangleIntegrator,
    SimpsonIntegrator,
    TrapezoidIntegrator,
)


def target_function(x):
    """Підінтегральна функція згідно з індивідуальним варіантом."""
    if abs(x) <= 1e-8:
        return -0.5
    return (math.cos(x) - 1.0) / (x**2)


def main():
    """Точка входу програми."""
    rect = RectangleIntegrator(target_function, 0, 1)
    trap = TrapezoidIntegrator(target_function, 0, 1)
    simps = SimpsonIntegrator(target_function, 0, 1)
    print(rect.adaptive_integrate())
    print(trap.adaptive_integrate())
    print(simps.adaptive_integrate())


if __name__ == "__main__":
    main()

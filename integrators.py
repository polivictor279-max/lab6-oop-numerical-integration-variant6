"""Модуль реалізації класів чисельного інтегрування."""


class BaseIntegrator:
    """Базовий клас для чисельного обчислення визначених інтегралів."""

    order = 1
    method_name = "Базовий метод"

    def __init__(self, func, a, b):
        """Ініціалізує підінтегральну функцію та межі інтегрування."""
        self.func = func
        self.a = a
        self.b = b

    @classmethod
    def from_dict(cls, func, params):
        """Альтернативний конструктор для створення інтегратора зі словника."""
        a, b = params.get('a'), params.get('b')
        return cls(func, a, b)

    @staticmethod
    def validate_bounds(a, b):
        """Перевіряє коректність меж інтегрування."""
        return a < b

    def integrate(self, n):
        """Обчислює наближене значення інтеграла для n розбиттів."""
        raise NotImplementedError

    def adaptive_integrate(self, eps=1e-4, initial_n=2):
        """Знаходить інтеграл із заданою точністю eps за правилом Рунге."""
        n = initial_n
        I_2n = self.integrate(2 * n)
        I_n = self.integrate(n)
        while abs(I_2n - I_n) / (2 ** self.order - 1) >= eps:
            n *= 2
            I_2n = self.integrate(2 * n)
            I_n = self.integrate(n)

        return I_2n + (I_2n - I_n) / (2 ** self.order - 1)
        

    def __str__(self):
        """Повертає рядкове представлення об'єкта інтегратора."""
        return (
            f"{self.method_name} на відрізку [{self.a}, {self.b}] "
            f"(порядок точності p={self.order})"
        )


class RectangleIntegrator(BaseIntegrator):
    """Обчислення інтеграла складеною формулою середніх прямокутників."""

    order = 2
    method_name = "Формула прямокутників"

    def __init__(self, func, a, b):
        """Ініціалізує підінтегральну функцію та межі інтегрування."""
        super().__init__(func, a, b)
        

    def integrate(self, n):
        """Обчислює наближене значення інтеграла для n розбиттів."""
        inner_sum = 0
        h = (self.b - self.a) / n
        for i in range(0, n):
            inner_sum += self.func(self.a + i * h + h / 2)

        return h * inner_sum


class TrapezoidIntegrator(BaseIntegrator):
    """Обчислення інтеграла складеною формулою трапецій."""

    order = 2
    method_name = "Формула трапецій"

    def __init__(self, func, a, b):
        """Ініціалізує підінтегральну функцію та межі інтегрування."""
        super().__init__(func, a, b)

    def integrate(self, n):
        """Обчислює наближене значення інтеграла для n розбиттів."""
        inner_sum = 0
        h = (self.b - self.a) / n
        for i in range(1, n):
            inner_sum += self.func(self.a + i * h)

        return h * ((self.func(self.a) + self.func(self.b)) / 2 + inner_sum)


class SimpsonIntegrator(BaseIntegrator):
    """Обчислення інтеграла складеною формулою Сімпсона."""

    order = 4
    method_name = "Формула Сімпсона"

    def __init__(self, func, a, b):
        """Ініціалізує підінтегральну функцію та межі інтегрування."""
        super().__init__(func, a, b)

    def integrate(self, n):
        """Обчислює наближене значення інтеграла для n розбиттів."""
        inner_sum1 = 0
        inner_sum2 = 0
        h = (self.b - self.a) / n
        for i in range(1, n, 2):
            inner_sum1 += self.func(self.a + i * h)
        for i in range(2, n - 1, 2):
                    inner_sum2 += self.func(self.a + i * h)

        return h / 3 * (self.func(self.a) + self.func(self.b) + 4 * inner_sum1 + 2 * inner_sum2)

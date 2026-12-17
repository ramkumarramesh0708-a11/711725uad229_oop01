class NoDiscount:
    def apply(self, amount):
        return amount


class PercentOff:
    def __init__(self, percent):
        self.percent = percent

    def apply(self, amount):
        return amount - amount * self.percent / 100


class FlatOff:
    def __init__(self, value):
        self.value = value

    def apply(self, amount):
        return max(0, amount - self.value)   # never below zero


class Checkout:
    def __init__(self, strategy):
        self.strategy = strategy

    def total(self, prices):
        return self.strategy.apply(sum(prices))


cart = [200, 300, 100]
checkout = Checkout(NoDiscount())
print(checkout.total(cart))
checkout.strategy = PercentOff(10)
print(checkout.total(cart))
checkout.strategy = FlatOff(50)
print(checkout.total(cart))
print(Checkout(FlatOff(1000)).total(cart))
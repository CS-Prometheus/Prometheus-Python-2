import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
sys.modules.pop("exercise", None)

import math
import pytest

from exercise import (
    Shape,
    Circle,
    Triangle,
    total_area,
    PaymentStrategy,
    CreditCard,
    PayPal,
    ShoppingCart,
)


def test_shape_is_abstract():
    with pytest.raises(TypeError):
        Shape()


def test_circle_area():
    assert Circle(2).area() == pytest.approx(math.pi * 4)


def test_triangle_area():
    assert Triangle(6, 4).area() == 12


def test_total_area():
    shapes = [Circle(1), Triangle(4, 2)]
    expected = math.pi + 4
    assert total_area(shapes) == pytest.approx(expected)


def test_credit_card_pay():
    cc = CreditCard("1234567890123456")
    assert cc.pay(29.99) == "Charged $29.99 to card ending 3456"


def test_paypal_pay():
    pp = PayPal("alice@example.com")
    assert pp.pay(10) == "Sent $10.00 via PayPal to alice@example.com"


def test_shopping_cart_with_credit_card():
    cart = ShoppingCart(CreditCard("1234567890123456"))
    cart.add("Book", 29.99)
    cart.add("Pen", 2.50)
    assert cart.checkout() == "Charged $32.49 to card ending 3456"


def test_shopping_cart_swap_strategy_no_cart_changes():
    cart = ShoppingCart(PayPal("bob@example.com"))
    cart.add("Widget", 9.99)
    assert cart.checkout() == "Sent $9.99 via PayPal to bob@example.com"

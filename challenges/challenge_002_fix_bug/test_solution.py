import pytest
from solution import ShoppingCart

def test_add_single_item():
    cart = ShoppingCart()
    cart.add_item("apple", 1.50, 3)
    assert cart.get_total() == 4.50

def test_add_multiple_items():
    cart = ShoppingCart()
    cart.add_item("apple", 1.50, 2)
    cart.add_item("banana", 0.75, 4)
    assert cart.get_total() == 6.00

def test_add_same_item_twice():
    cart = ShoppingCart()
    cart.add_item("apple", 1.00, 2)
    cart.add_item("apple", 1.00, 3)
    assert cart.get_total() == 5.00  # Should have 5 apples total

def test_remove_item():
    cart = ShoppingCart()
    cart.add_item("apple", 1.00, 5)
    cart.remove_item("apple", 2)
    assert cart.get_total() == 3.00  # Should have 3 left

def test_remove_all_items():
    cart = ShoppingCart()
    cart.add_item("apple", 1.00, 3)
    cart.remove_item("apple", 3)
    assert cart.get_total() == 0.00

def test_discount_10_percent():
    cart = ShoppingCart()
    cart.add_item("apple", 10.00, 1)
    assert cart.apply_discount(10) == 9.00

def test_discount_50_percent():
    cart = ShoppingCart()
    cart.add_item("item", 100.00, 1)
    assert cart.apply_discount(50) == 50.00

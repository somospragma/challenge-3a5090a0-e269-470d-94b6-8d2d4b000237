import pytest
from src.product import Product, ElectronicProduct, BookProduct


def test_product_init():
    product = Product('Test Product', 10.0, 100)
    assert product.name == 'Test Product'
    assert product.price == 10.0
    assert product.stock == 100


def test_electronic_product_init():
    product = ElectronicProduct('Test Electronic Product', 100.0, 50, 12)
    assert product.name == 'Test Electronic Product'
    assert product.price == 100.0
    assert product.stock == 50
    assert product.warranty_period == 12


def test_book_product_init():
    product = BookProduct('Test Book Product', 20.0, 200, 'Test Author')
    assert product.name == 'Test Book Product'
    assert product.price == 20.0
    assert product.stock == 200
    assert product.author == 'Test Author'


def test_get_info():
    electronic_product = ElectronicProduct('Test Electronic Product', 100.0, 50, 12)
    book_product = BookProduct('Test Book Product', 20.0, 200, 'Test Author')
    assert electronic_product.get_info() == 'Test Electronic Product, Price: 100.0, Stock: 50, Warranty: 12 months'
    assert book_product.get_info() == 'Test Book Product, Price: 20.0, Stock: 200, Author: Test Author'
import pytest
from solution import binary_search

def test_found_middle():
    assert binary_search([1, 2, 3, 4, 5], 3) == 2

def test_found_first():
    assert binary_search([1, 2, 3, 4, 5], 1) == 0

def test_found_last():
    assert binary_search([1, 2, 3, 4, 5], 5) == 4

def test_not_found():
    assert binary_search([1, 2, 3, 4, 5], 6) == -1

def test_empty_array():
    assert binary_search([], 1) == -1

def test_single_element_found():
    assert binary_search([5], 5) == 0

def test_single_element_not_found():
    assert binary_search([5], 3) == -1

def test_large_array():
    arr = list(range(1, 10000))
    assert binary_search(arr, 5000) == 4999

def test_duplicates():
    # Any valid index is acceptable
    result = binary_search([1, 2, 3, 3, 3, 4, 5], 3)
    assert result in [2, 3, 4]

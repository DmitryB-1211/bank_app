import pytest
from src.generators import filter_by_currency, transaction_descriptions, card_number_generator


def test_card_number_generator():
    expected_result = ['0000 0000 0000 0001',
                       '0000 0000 0000 0002',
                       '0000 0000 0000 0003',
                       '0000 0000 0000 0004',
                       '0000 0000 0000 0005']
    result = list(card_number for card_number in card_number_generator(1, 5))
    assert result == expected_result


def test_generator_out_of_range():
    with pytest.raises(ValueError):
        list(card_number_generator(9_999_999_999_999_999, 10_000_000_000_000_000))


def test_transaction_descriptions(transactions):
    descriptions = transaction_descriptions(transactions)
    assert next(descriptions) == 'Перевод организации'


def test_descriptions_empty_list():
    """Пустой список — генератор сразу пуст."""
    gen = transaction_descriptions([])
    assert list(gen) == []
    with pytest.raises(StopIteration):
        next(gen)


def test_filter_by_currency_USD(transactions):
    usd_transactions = filter_by_currency(transactions, "USD")
    assert next(usd_transactions) == {'id': 939719570,
                                      'state': 'EXECUTED',
                                      'date': '2018-06-30T02:08:58.425572',
                                      'operationAmount': {
                                          'amount': '9824.07',
                                          'currency': {
                                              'name': 'USD',
                                              'code': 'USD'
                                          }
                                      },
                                      'description': 'Перевод организации',
                                      'from': 'Счет 75106830613657916952',
                                      'to': 'Счет 11776614605963066702'}


def test_filter_by_currency_RUB(transactions):
    rub_transactions = filter_by_currency(transactions, "RUB")
    assert next(rub_transactions) == {'id': 873106923,
                                      'state': 'EXECUTED',
                                      'date': '2019-03-23T01:09:46.296404',
                                      'operationAmount': {
                                          'amount': '43318.34',
                                          'currency': {
                                              'name': 'руб.',
                                              'code': 'RUB'
                                          }
                                      },
                                      'description': 'Перевод со счета на счет',
                                      'from': 'Счет 44812258784861134719',
                                      'to': 'Счет 74489636417521191160'
                                      }


def test_filter_by_currency_missing_currency(transactions):
    """Если транзакций в валюте нет"""
    gen = filter_by_currency(transactions, "EUR")
    with pytest.raises(StopIteration):
        next(gen)


def test_filter_by_currency_empty_list():
    """Пустой список"""
    gen = filter_by_currency([], "USD")
    with pytest.raises(StopIteration):
        next(gen)

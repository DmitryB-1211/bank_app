def filter_by_currency(transactions, currency_code):
    """Возвращает итератор (генератор), выдающий транзакции
    с валютой, соответствующей заданной."""
    for transaction in transactions:
        if transaction.get("operationAmount", {}) \
                .get("currency", {}) \
                .get("code") == currency_code:
            yield transaction


def transaction_descriptions(transactions):
    """Генератор, который по очереди возвращает описания транзакций."""
    for transaction in transactions:
        yield transaction.get("description", "")


def card_number_generator(start, stop):
    """Генератор номеров карт в диапазоне [start, stop].
    Выдаёт номера в формате XXXX XXXX XXXX XXXX,
    дополняя число нулями слева до 16 цифр.
    """
    for number in range(start, stop + 1):
        card_number = f"{number:016d}"
        formatted = " ".join(card_number[i:i + 4] for i in range(0, 16, 4))
        yield formatted

#for card_number in card_number_generator(10000, 20000):
#   print(card_number)

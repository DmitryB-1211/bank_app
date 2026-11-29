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
    Выдаёт номера в формате XXXX XXXX XXXX XXXX
    """
    for number in range(start, stop + 1):
        if start < 0 or stop > 9_999_999_999_999_999:
            raise ValueError("Номер карты должен быть 16-значным: от 0 до 9999999999999999")
        card_number = f"{number:016d}"
        formatted = " ".join(card_number[i:i + 4] for i in range(0, 16, 4))
        yield formatted



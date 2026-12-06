import pytest
from src.decorators import log


def test_log_success_to_console(capsys):
    """Проверка выполнения: в консоль пишется 'имя ok', результат возвращается."""

    @log()
    def add(x, y):
        return x + y

    result = add(2, 3)

    assert result == 5
    captured = capsys.readouterr()
    assert "add ok" in captured.out


def test_log_success_to_file(tmp_path, capsys):
    """Успешное выполнение с filename: запись в файл, в консоль ничего не падает."""

    logfile = tmp_path / "log.txt"

    @log(filename=str(logfile))
    def multiply(a, b):
        return a * b

    result = multiply(3, 4)

    assert result == 12
    assert logfile.read_text(encoding="utf-8").strip() == "multiply ok"
    # вывод в консоль не перехвачен — capsys подтверждает, что туда ничего не писали
    assert capsys.readouterr().out == ""


def test_log_error_to_file(tmp_path):
    """Ошибка с filename: тип ошибки и параметры записываются в файл."""

    logfile = tmp_path / "log.txt"

    @log(filename=str(logfile))
    def get_item(mapping, key):
        return mapping[key]

    with pytest.raises(KeyError):
        get_item({"a": 1}, "b")

    content = logfile.read_text(encoding="utf-8")
    assert "get_item error: KeyError" in content
    assert "Inputs: ({'a': 1}, 'b'), {}" in content


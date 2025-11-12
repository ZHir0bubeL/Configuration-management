import argparse
import requests

# Этап 1
def validate_positive_int(value):
    ivalue = int(value)

    return ivalue


def stage_1():
    parser = argparse.ArgumentParser(
        description="Анализатор зависимостей пакетов",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter
    )

    parser.add_argument(
        "-pn", "--package_name",
        type=str,
        default="axum",
        help="Имя анализируемого пакета"
    )

    parser.add_argument(
        "-a", "--address",
        type=str,
        default="https://crates.io/api/v1/crates/axum/0.8.6",
        help="URL репозитория или путь к тестовому репозиторию"
    )

    parser.add_argument(
        "-tm", "--test_mode",
        type=str,
        choices=["low", "medium", "high"],
        default="low",
        help="Режим работы с тестовым репозиторием (low/medium/high)"
    )

    parser.add_argument(
        "-on", "--output_name",
        type=str,
        default="graph.d2",
        help="Имя файла для сохранения графа"
    )

    parser.add_argument(
        "-aii", "--ascii_tree",
        type=str,
        choices=["yes", "no"],
        default="no",
        help="Вывод в формате ASCII-дерева (yes/no)"
    )

    parser.add_argument(
        "-d", "--depth",
        type=validate_positive_int,
        default=3,
        help="Максимальная глубина анализа"
    )

    args = parser.parse_args()

    if args.depth <= 0:
        print(f"{args.depth} не является положительным числом")
        return

    print("Параметры конфигурации:")
    print(f"  package_name: {args.package_name}")
    print(f"  address: {args.address}")
    print(f"  test_mode: {args.test_mode}")
    print(f"  output_name: {args.output_name}")
    print(f"  ascii_tree: {args.ascii_tree}")
    print(f"  depth: {args.depth}")


# Этап 2
def stage_2():
    url = "https://crates.io/api/v1/crates/axum/0.8.6/dependencies"
    answer = requests.get(url).json()["dependencies"]
    for i in range(len(answer)):
        for key in answer[i]:
            if type(answer[i][key]) == list:
                if len(answer[i][key]) != 0:
                    print(key + ': ' + ", ".join(answer[i][key]))
                else:
                    print(key + ': -')
            else:
                print(key + ': ' + str(answer[i][key]))


# Вызов!!!!!!
print("Работу какого этапа продемонстрировать?")
print("Введите цифру:")
stage = int(input())
if stage == 1:
    stage_1()
elif stage == 2:
    stage_2()
else:
    print("Такого этапа не существует, либо вы ввели неправильный формат!")
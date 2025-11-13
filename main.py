import argparse
import requests

def arg_parser():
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
        type=int,
        default=2,
        help="Максимальная глубина анализа"
    )

    args = parser.parse_args()

    if args.depth <= 0:
        args.depth = 0

    return args


def get_package_info(url):
    parts = url.split('/')
    package_name = parts[6]
    package_version = parts[7]

    return package_name, package_version

def clean_version(req):
    cleaned = ""
    for char in req:
        if char.isdigit() or char == '.':
            cleaned += char
    return cleaned

def get_dependencies(dep_name, dep_version):
    # url = "https://crates.io/api/v1/crates/axum/0.8.6/dependencies"
    response = requests.get(f"https://crates.io/api/v1/crates/{dep_name}/{clean_version(dep_version)}/dependencies")
    data = response.json()
    try:
        dependencies = data["dependencies"]
        # print("ok")
    except:
        # print('skip')
        return 0

    # stage 2
    # print("Прямые зависимости пакета axum:")
    # for dep in dependencies:
    #     print(f"Пакет: {dep['crate_id']}; Версия: {dep['req']}")
    return dependencies

def tree_assembler(head_name, head_version, max_depth):
    d2 = "direction: right\n"
    queue = []
    visited = []

    queue.append((head_name, head_version, 1))
    visited.append(head_name)

    while queue:
        name, version, current_depth  = queue.pop(0)
        dependencies = get_dependencies(name, version)
        if not dependencies:
            continue
        for dep in dependencies:
            if dep['optional']:
                continue
            dep_name = dep['crate_id']
            d2 += f"{name} -> {dep_name}\n"

            if current_depth < max_depth and dep_name not in visited:
                visited.append(dep_name)
                queue.append((dep_name, dep['req'], current_depth + 1))

    return d2


if __name__ == "__main__":
    args = arg_parser()

    name, version = get_package_info(args.address)

    tree = tree_assembler(name, version, args.depth)

    with open(args.output_name, 'w') as f:
        f.write(tree)
    print(f"D2 файл сохранен: {args.output_name}")

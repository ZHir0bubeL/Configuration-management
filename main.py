import argparse
import requests

# Этап 1
def stage_1():
    parser = argparse.ArgumentParser()
    parser.add_argument("-pn", "--package_name", type=str, default="axum")
    parser.add_argument("-a", "--address", type=str, default="crates.io/api/v1/crates/axum/0.8.6")
    parser.add_argument("-t", "--teat", type=str, default="low")
    parser.add_argument("-on", "--output_name", type=str, default="graph.d2")
    parser.add_argument("-aii", "--ascii", type=str, default="no")
    parser.add_argument("-d", "--deep", type=int, default=3)
    args = parser.parse_args()
    command = input()
    print(args.input())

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
listToSort = []

n = 5
print("Введите ", n, " чисел для сортировки")

for i in range(n):
    listToSort.append(int(input()))
while True:
    answer = input("Для сортировки по возрастанию введите \"возр\"\nдля сортировки по убыванию введите \"убыв\"\n")
    if answer == "возр":
        for i in range(n - 1):
            for j in range(n - 1 - i):
                if listToSort[j] > listToSort[j + 1]:
                    listToSort[j], listToSort[j + 1] = listToSort[j + 1], listToSort[j]
        break
    elif answer == "убыв":
        for i in range(n - 1):
            for j in range(n - 1 - i):
                if listToSort[j] < listToSort[j + 1]:
                    listToSort[j], listToSort[j + 1] = listToSort[j + 1], listToSort[j]
        break
    else:
        print("Попробуйте еще раз")

print("Отсортированный список")
print(listToSort)

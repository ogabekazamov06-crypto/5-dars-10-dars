from  multiprocessing import Process

from soupsieve.util import lower


#1
def sum_digits(n):
    s = 0
    for i in str(n):
        s += int(i)
    print(f"1 {n}")

#2
def convert_seconds(sec):
    kun = sec//86400
    sec = sec %86400

    soat = sec //3600
    sec =  sec % 3600

    minut = sec //60
    sec = sec % 60
    print(f"2) {kun} kun, {soat} soat, {minut} minut, {sec} sekund")

#3
def capitalize_words(names):
    result = []
    for i in names:
        capitalized = i.capitalize()
        result.append(capitalized)
    print(result)

#4
def filter_scores(scores):
    result = []
    for i in scores:
        if i > 75:
            result.append(i)
    print(result)

#5
def palindrome(words):
    result = []
    for i in words:
        lower_word = i.lower()
        word = lower_word[::-1]
        if lower_word == word:
            result.append(i)
    print(result)

#6
def replase(text):
    result = ""
    for i in text:
        if i == 'e':
            result += '3'
        else:
            result += i
    print(result)

if __name__ == "__main__":
    tasks =[
        (sum_digits, (108,)),
        (convert_seconds, (91000,)),
        (capitalize_words, (['alfred','tabitha','william','arla'],)),
        (filter_scores, ([66,90,68,59,76,60,88,74,81,65],)),
        (palindrome, (['Anna','Alexey','Alla','Kazak','Dom'],)),
        (replase, ("hello everyone",))
    ]
    processes =[]
    for func, args in tasks:
        p = Process(target=func,args=args)
        processes.append(p)
    for i in processes:
        print(f"Starting process {i.name}")
        p.start()
        print(f"Process {p.name} started")

    for j in processes:
        print(f"Joining process {j.name}")
        j.join()
        print(f"Process {j.name} finished")




# 1
def sum_1_to_n(n):
    if n == 1:
        return 1
    else:
        return n + sum_1_to_n(n-1)


# 2
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)


# 3
def sum_of_digits(n):
    if n == 0:
        return 0
    else:
        return n % 10 + sum_of_digits(n // 10)


# 4
def print_1_to_n(n):
    if n > 1:
        print_1_to_n(n-1)
    print(n, end=' ')


# 5
def print_n_to_1(n):
    print(n, end=' ')
    if n > 1:
        print_n_to_1(n-1)

n = 5

print("1) 1 dan n gacha yig‘indi:", sum_1_to_n(n))
print("2) Faktorial:", factorial(n))
print("3) Raqamlar yig‘indisi:", sum_of_digits(123))
print("4) 1 dan n gacha sonlar: ", end='')
print_1_to_n(n)
print("\n5) n dan 1 gacha sonlar: ", end='')
print_n_to_1(n)

# рекурсия
def func_3(number: int) -> None:
    print(f'Down: number = {number}')
    print(f'Up: number = {number}')


def func_2(number: int) -> None:
    print(f'Down: number = {number}')
    func_3(number - 1)
    print(f'Up: number = {number}')



def func_1(number: int) -> None:
    print(f'Down: number = {number}')
    func_2(number - 1)
    print(f'Up: number = {number}')


func_1(3)


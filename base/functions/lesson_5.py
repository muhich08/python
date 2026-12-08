# функциянын параметри args, жана Kwargs
def func_args(* args):
    print(sum(args))  # бул порядковый оргумент args ке кирет. args tuple га да кирет.
func_args(1, 2, 3, 4, 5)

def func_kwargs(**kwargs):
    for key, value in kwargs.items():
       print(f"{key} = {value}")     # бул именой оргумент kwargs ка кирет. kwargs dict ке да кирет.
func_kwargs(name="python", age="18")

# эми экоону чогу колдонуп королу.
def func(*args, **kwargs):
    print(f"args -> {args}")
    print(f"kwargs -> {kwargs}")
func(1, 2, 3, 4, 5, a=1, b=2, c=3)

# дагы бир функция isinstance
print(isinstance(5.3, (int, float))) # isinstance() бул сурайт мисалы:
# 5 int тибине киреби же float тибине киреби деп сурап жатат.

def filter_by_type(*args, **kwargs):
    type_filter = kwargs.get("type_filter", str)
    return [argument for argument in args if isinstance(argument, type_filter)]

    for argument in args:
        if isinstance(argument, type_filter):
            result.append(argument)
    return result
print(filter_by_type(1, 2, 3, "hello", 0.23, type_filter=float))
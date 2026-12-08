from converter import convert_currency

from_cur = "USD"
to_cur = "RUB"
amount = "6"

res = convert_currency(amount=amount, from_currency=from_cur, to_currency=to_cur)
print(res)
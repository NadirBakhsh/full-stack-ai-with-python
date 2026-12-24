# Nonlocal vs Global
# global  -> change a variable that lives at the top of the file (whole shop)
# nonlocal -> change a variable that lives in the outer function (one cashier's shift)

shop_name = "Nadir Chai"
total_cups_sold = 0  # global: shared by the whole shop


def sell_chai(cups):
    global total_cups_sold
    total_cups_sold += cups
    print(f"{shop_name} sold {cups} cups. Shop total: {total_cups_sold}")


def start_shift(cashier):
    cups_this_shift = 0  # enclosing: only this cashier's shift

    def take_order(cups):
        nonlocal cups_this_shift
        cups_this_shift += cups
        sell_chai(cups)
        print(f"{cashier} sold {cups_this_shift} cups this shift")

    return take_order


ali = start_shift("Ali")
sara = start_shift("Sara")

ali(2)
ali(1)
sara(3)

print("Final shop total:", total_cups_sold)

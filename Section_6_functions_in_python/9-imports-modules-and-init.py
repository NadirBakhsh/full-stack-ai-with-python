# Imports, modules, and __init__.py
# module  : one .py file, like chai_utils.py
# package : a folder with __init__.py, like chai_shop/
# import  : use code from another file without copying it

import chai_utils
from chai_shop import SHOP_NAME, today_menu, add_vat

print(SHOP_NAME)
print("Menu:", today_menu())

bill = chai_utils.chai_price(3, 50)
print("Bill:", bill)
print("Bill with VAT:", add_vat(bill))

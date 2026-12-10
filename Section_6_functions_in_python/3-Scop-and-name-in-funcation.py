# Scopes and Name Resolution (LEGB rule)
# Python looks up a name in this order:
#   L - Local      : inside the current function
#   E - Enclosing  : in the outer function (if nested)
#   G - Global     : top level of the script
#   B - Built-in   : Python's built-in names (len, print, ...)

x = "global"


def outer():
    x = "enclosing"

    def inner():
        x = "local"
        print(x)  # local

    inner()
    print(x)  # enclosing


outer()
print(x)  # global
print(len("abc"))  # built-in


# Modifying outer variables
counter = 0


def increment():
    global counter  # use the global variable
    counter += 1


def outer_counter():
    count = 0

    def inner():
        nonlocal count  # use the enclosing variable
        count += 1

    inner()
    return count


increment()
print(counter)  # 1
print(outer_counter())  # 1

lines = open('input.txt').read().split()
r,c = int(lines[-3].replace(",","")), int(lines[-1].replace(".",""))


def get_code_at_index(i):
    """
    so, if the top left is index 1, then subtract 1 to i before passing it in here!
    :param i: index of code, starting at 0
    :return: code at index
    """
    c = 20151125
    for i in range(i):
        c = (c*252533)%33554393
    return c

def return_index(r,c):
    return (r+c-2)*(r+c-1)/2 + c
i = int(return_index(r,c))
print(get_code_at_index(i-1))
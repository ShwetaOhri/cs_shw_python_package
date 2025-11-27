
def dict_demo():
    d = {'a': 1, 'b': 2}
    return d, d['a'], d.get('c', 'Not Found')

def sort_list(lst):
    return sorted(lst)

def list_comprehension_demo():
    return [x**2 for x in range(5)]

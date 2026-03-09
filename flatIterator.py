class FlatIterator:

    def __init__(self, list_of_list):
        self.list_of_lists = list_of_list


    def __iter__(self):
        self.cursor = 0
        self.limit = 0
        return self

    def __next__(self):
        if self.limit >= len(self.list_of_lists):
            raise StopIteration
        included_list = self.list_of_lists[self.limit]
        if self.cursor >= len(included_list):
            self.limit += 1
            self.cursor = 0
            return self.__next__()

        item = included_list[self.cursor]
        self.cursor +=1
        return item

list_of_lists_1 = [
    ['a', 'b', 'c'],
    ['d', 'e', 'f', 'h', False],
    [1, 2, None]
]

iterable_item = FlatIterator(list_of_lists_1)
for i in iterable_item:
    print(i)



def test_1():

    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):

        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]


if __name__ == '__main__':
    test_1()
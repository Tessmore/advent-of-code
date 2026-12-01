import collections
import collections.abc


def _identity(s):
    '''
    Default mutator function.
    '''
    return s

# Source - https://stackoverflow.com/a/43200449
# Posted by Kevin J. Chase, modified by community. See post 'Timeline' for change history
# Retrieved 2026-12-01, License - CC BY-SA 3.0
class CustomCounter(collections.abc.MutableMapping):
    '''
    Overrides the 5 methods of a MutableMapping:
    __getitem__, __setitem__, __delitem__, __iter__, __len__

    ...and the 3 non-Mapping methods of Counter:
    elements, most_common, subtract
    '''

    def __init__(self, values=None, *, mutator=_identity):
        self._mutator = mutator
        if values is None:
            self._counter = collections.Counter()
        else:
            values = (self._mutator(v) for v in values)
            self._counter = collections.Counter(values)
        return

    def __getitem__(self, item):
        return self._counter[self._mutator(item)]

    def __setitem__(self, item, value):
        self._counter[self._mutator(item)] = value
        return

    def __delitem__(self, item):
        del self._counter[self._mutator(item)]
        return

    def __iter__(self):
        return iter(self._counter)

    def __len__(self):
        return len(self._counter)

    def __repr__(self):
        return ''.join([
          self.__class__.__name__,
          '(',
          repr(dict(self._counter)),
          ')'
          ])

    def elements(self):
        return self._counter.elements()

    def most_common(self, n):
        return self._counter.most_common(n)

    # Custom implementation for part 2
    def least_common(self, n):
        return self._counter.most_common()[:-n-1:-1]

    def subtract(self, values):
        if isinstance(values, collections.abc.Mapping):
            values = {self._mutator(k): v for k, v in values.items()}
            return self._counter.subtract(values)
        else:
            values = (self._mutator(v) for v in values)
            return self._counter.subtract(values)


def mutator(s):
    return int(s)


words = list()

while True:
    try:
        line = input()
        words.append(line)

    except EOFError:
        break


ctr = CustomCounter(words, mutator=mutator)

# Part 1

# common = ctr.most_common(3)
# print(common[0][0] * common[1][0] * common[2][0])

# Part 2

least = ctr.least_common(3)
print(least[0][0] * least[1][0] * least[2][0])

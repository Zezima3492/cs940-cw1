"""Generic stable binary min-heap."""

from exceptions import HeapError


class Heap:
    """A binary min-heap that stores objects based on priority."""

    def __init__(self):
        self.data = []
        self.counter = 0

    def compare(self, first, second):
        """Compare two entries using their priority and insertion order."""

        if first[0] < second[0]:
            return True

        if second[0] < first[0]:
            return False

        return first[1] < second[1]

    def move_up(self, index):
        """Move an entry up until the heap property is satisfied."""

        item = self.data[index]

        while index > 0:
            parent = (index - 1) // 2

            if self.compare(item, self.data[parent]):
                self.data[index] = self.data[parent]
                index = parent
            else:
                break

        self.data[index] = item

    def move_down(self, index):
        """Move an entry down until the heap property is satisfied."""

        item = self.data[index]
        size = len(self.data)

        while True:
            child = 2 * index + 1

            if child >= size:
                break

            # find the smaller child
            if child + 1 < size and self.compare(
                self.data[child + 1], self.data[child]
            ):
                child = child + 1

            if self.compare(self.data[child], item):
                self.data[index] = self.data[child]
                index = child
            else:
                break

        self.data[index] = item

    def push(self, key, obj):
        """Add an object to the heap."""

        entry = (key, self.counter, obj)

        self.data.append(entry)
        self.counter += 1

        self.move_up(len(self.data) - 1)

    def pop(self):
        """Remove and return the object with the smallest priority."""

        if not self.data:
            raise HeapError("pop from an empty heap")

        first = self.data[0]
        last = self.data.pop()

        if self.data:
            self.data[0] = last
            self.move_down(0)

        return first[2]

    def peek(self):
        """Return the smallest object without removing it."""

        if not self.data:
            raise HeapError("peek at an empty heap")

        return self.data[0][2]

    def ksmallest(self, k):
        """Return the k objects with the smallest priorities without changing the heap."""

        if not isinstance(k, int) or isinstance(k, bool):
            raise HeapError("k must be an integer")

        if k < -1:
            raise HeapError("k must be -1, 0 or a positive integer")

        size = len(self.data)

        if k == -1 or k > size:
            k = size

        if k == 0:
            return []

        result = []

        # temporary min-heap that keeps track of the next candidates to examine when finding the k smallest elements.
        frontier = [0]

        # compare heap entries using their indices
        def compare_indices(first, second):
            return self.compare(self.data[first], self.data[second])

        while frontier and len(result) < k:
            # get the smallest entry from the frontier
            index = frontier[0]
            result.append(self.data[index][2])

            last = frontier.pop()

            if frontier:
                frontier[0] = last

                # restore the frontier heap
                move_index_down(frontier, 0, compare_indices)

            # add the children of the current entry
            for child in (2 * index + 1, 2 * index + 2):
                if child < size:
                    frontier.append(child)
                    move_index_up(frontier, len(frontier) - 1, compare_indices)

        return result

    @classmethod
    def heapify(cls, items):
        """Create a heap from a list of key and object pairs."""

        heap = cls()
        entries = []

        for index, item in enumerate(items):
            try:
                key, obj = item
            except (TypeError, ValueError):
                raise HeapError(
                    f"item {index} is not a (key, object) pair: {item!r}"
                ) from None

            entries.append((key, index, obj))

        heap.data = entries
        heap.counter = len(entries)

        # build the heap from the bottom up
        for index in range(len(entries) // 2 - 1, -1, -1):
            heap.move_down(index)

        return heap

    def __len__(self):
        """Return the number of objects in the heap."""

        return len(self.data)

    def __bool__(self):
        """Check whether the heap contains any objects."""

        return len(self.data) > 0

    def __repr__(self):
        """Return a readable representation of the heap."""

        if not self.data:
            return "Heap(size=0)"

        return f"Heap(size={len(self.data)}, min_key={self.data[0][0]!r})"


# helper functions for the auxiliary heap used by ksmallest
def move_index_up(heap, index, compare):
    """Move an index up in the auxiliary heap."""

    item = heap[index]

    while index > 0:
        parent = (index - 1) // 2

        if compare(item, heap[parent]):
            heap[index] = heap[parent]
            index = parent
        else:
            break

    heap[index] = item


def move_index_down(heap, index, compare):
    """Move an index down in the auxiliary heap."""

    item = heap[index]
    size = len(heap)

    while True:
        child = 2 * index + 1

        if child >= size:
            break

        if child + 1 < size and compare(heap[child + 1], heap[child]):
            child += 1

        if compare(heap[child], item):
            heap[index] = heap[child]
            index = child
        else:
            break

    heap[index] = item

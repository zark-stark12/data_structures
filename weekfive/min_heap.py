# Name: Felipe Zarco
# OSU Email:zarcoj@oregonstate.edu
# Course: CS261 - Data Structures
# Assignment: 5
# Due Date:
# Description: Min Heap Array implementation


from dynamic_array import *


class MinHeapException(Exception):
    """
    Custom exception to be used by MinHeap class
    DO NOT CHANGE THIS CLASS IN ANY WAY
    """
    pass


class MinHeap:
    def __init__(self, start_heap=None):
        """
        Initialize a new MinHeap
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        self._heap = DynamicArray()

        # populate MinHeap with initial values (if provided)
        # before using this feature, implement add() method
        if start_heap:
            for node in start_heap:
                self.add(node)

    def __str__(self) -> str:
        """
        Return MinHeap content in human-readable form
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        heap_data = [self._heap[i] for i in range(self._heap.length())]
        return "HEAP " + str(heap_data)

    def add(self, node: object) -> None:
        """
        class funcation add

        Adds the new node or object to the MinHeap object
        
        Args:
            node (object): python object to add to the heap

        Return:
            None
        """
        # Check if the heap is empty, thus just addd the value as the root
        if self._heap.is_empty():
            self._heap.append(node)
        else:
            # initialize values for insert ix
            ix = self._heap.length()
            self._heap.append(node)
            parent_ix = self._parent_index(ix)
            while ix > 0:
                parent_ix = self._parent_index(ix)
                # if the values of the parent are greater than the current value then swap
                if self._heap.get_at_index(ix) < self._heap.get_at_index(parent_ix):
                    self._swap_vals(ix, parent_ix)
                    # update the ix now to the parent index
                    ix = parent_ix
                else:
                    break

    def is_empty(self) -> bool:
        """
        class function is_empty
        
        Check if the heap or dynamic array is empty
        
        Args:
            None

        Return:
            bool if whether the heap is empty
        """
        return self._heap.is_empty()

    def get_min(self) -> object:
        """
        class funciton get_min

        returns the min value of the heap. If the heap is empty it will raise an exception

        Args:
            None

        Return:
            min value of the heap (python object)
        """
        if self.is_empty():
            raise MinHeapException
        else:
            return self._heap.get_at_index(0)

    def remove_min(self) -> object:
        """
        class function remove_min

        function "pops" the min value stored at the head of the heap
        and readjusts the heap accordingly to replace the min at the head.

        If the heap is empty an exception will be raised

        Args:
            None

        Returns:
            head of the heap which is the minimum value (python object)

        """
        if self.is_empty():
            raise MinHeapException
        else:
            return_val = self._heap.get_at_index(0)
            # edge case to handle heap size of 1
            if self.size() == 1:
                self._heap.remove_at_index(0)
                return return_val
            last_ix = self.size() - 1
            self._heap.set_at_index(0, self._heap.get_at_index(last_ix))
            # Delete last node in O(1)
            self._heap.remove_at_index(last_ix)
            parent_ix = 0

            size = self.size()
            
            while True:
                left_ix = self._left_child_index(parent_ix)
                right_ix = self._right_child_index(parent_ix)
                # if we've gone past our size, exit the loop
                # left index will be smaller than right so if we past this then that's too far
                if left_ix >= size:
                    break
                # Lets init our swap index
                swap_ix = left_ix
                if right_ix < size and self._heap.get_at_index(right_ix) < self._heap.get_at_index(left_ix):
                    # if right child is smaller than our left child, then swap to the right index
                    swap_ix = right_ix
                # if the value is smaller than our parent, then swap the parent and the smaller value
                if self._heap.get_at_index(swap_ix) < self._heap.get_at_index(parent_ix):
                    self._swap_vals(parent_ix, swap_ix)
                    parent_ix = swap_ix
                else:
                    break

            return return_val

    def _percolate_down(self, da: DynamicArray, parent_ix: int, size: int=None):
        # Let's add a size tracker for using this during heap sort
        if size is None:
            size = da.length()
        # Mimic same logic from remove_min
        while True:
            left_ix = self._left_child_index(parent_ix)
            right_ix = self._right_child_index(parent_ix)
            # if we've gone past our size, exit the loop
            # left index will be smaller than right so if we past this then that's too far
            if left_ix >= size:
                break
            # Lets init our swap index
            swap_ix = left_ix
            if right_ix < size and da.get_at_index(right_ix) < da.get_at_index(left_ix):
                # if right child is smaller than our left child, then swap to the right index
                swap_ix = right_ix
            # if the value is smaller than our parent, then swap the parent and the smaller value
            if da.get_at_index(swap_ix) < da.get_at_index(parent_ix):
                temp_val = da.get_at_index(parent_ix)
                da.set_at_index(parent_ix, da.get_at_index(swap_ix))
                da.set_at_index(swap_ix, temp_val)
                parent_ix = swap_ix
            else:
                break

    def build_heap(self, da: DynamicArray) -> None:
        """
        class function build_heap

        Function that helps build a heap from an unsorted array

        Args:
            da (DynamicArray): Dyanmic array to build array from

        Return:
            None
        """
        # Lets initialize the heap first off and add each value
        # this should be O(n) total
        size = da.length()
        self._heap = DynamicArray()
        for i in range(size):
            self._heap.append(da.get_at_index(i))

        # let's adjust the heap ordering starting from the last non-leaf node
        # then move our way up to the root
        # steal what we did from remove min
        for ix in range(self._heap.length() // 2 -1, -1, -1):
            # utilize private helper function percolate down
            self._percolate_down(self._heap, ix)


    def _parent_index(self, ix: int) -> int:
        """private helper function to get the parent idnex"""
        return (ix - 1) // 2

    def _left_child_index(self, ix: int) -> int:
        """private helper class function to return the left child index number"""
        return 2*ix + 1

    def _right_child_index(self, ix: int) -> int:
        """private helper class function to return right child index number"""
        return 2*ix + 2

    def _swap_vals(self, swap_ix, other_ix):
        temp_val = self._heap.get_at_index(swap_ix)
        self._heap.set_at_index(swap_ix, self._heap.get_at_index(other_ix))
        self._heap.set_at_index(other_ix, temp_val)

    def size(self) -> int:
        """
        class function size


        """
        return self._heap.length()

    def clear(self) -> None:
        """
        TODO: Write this implementation
        """
        self._heap = DynamicArray()

    def _heapsort(self, da:DynamicArray):
        """private class function wrapper to conduct heap sort"""
        # First step we build the heap of the given array
        size = da.length()
        for ix in range(size // 2 - 1, -1, -1):
            self._percolate_down(da, ix, size)
        # use k counter / tracker to iterate and apply the sort
        k = size - 1
        for ix in range(k, -1, -1):
            # swap min and kth element
            min_ele = da.get_at_index(0)
            da.set_at_index(0, da.get_at_index(ix))
            da.set_at_index(ix, min_ele)
            # we percolate down until k!
            self._percolate_down(da, 0, size=ix)


def heapsort(da: DynamicArray) -> None:
    """
    public function heapsort

    This function is a wrapper function that is used around the MinHeap class
    to apply the heapsort function and the MinHeap utilities to apply heapsort.

    This function takes a DynamicArray that is sorted or unsorted and builds a 
    sorted heap with the provided array.

    Args:
        da (DynamicArray): DyanmicArray to build the sorted heap from in place

    Return:
        None
    """
    # first step build a heap of the given array
    heap = MinHeap()
    heap._heapsort(da)
    



# It's highly recommended that you implement the following optional          #
# helper function for percolating elements down the MinHeap. You can call    #
# this from inside the MinHeap class. You may edit the function definition.  #
# Move this function as a private class function
# def _percolate_down(da: DynamicArray, parent: int) -> None:
#     """
#     TODO: Write your implementation
#     """
#     pass


# ------------------- BASIC TESTING -----------------------------------------


if __name__ == '__main__':

    print("\nPDF - add example 1")
    print("-------------------")
    h = MinHeap()
    print(h, h.is_empty())
    for value in range(300, 200, -15):
        h.add(value)
        print(h)

    print("\nPDF - add example 2")
    print("-------------------")
    h = MinHeap(['fish', 'bird'])
    print(h)
    for value in ['monkey', 'zebra', 'elephant', 'horse', 'bear']:
        h.add(value)
        print(h)

    print("\nPDF - is_empty example 1")
    print("-------------------")
    h = MinHeap([2, 4, 12, 56, 8, 34, 67])
    print(h.is_empty())

    print("\nPDF - is_empty example 2")
    print("-------------------")
    h = MinHeap()
    print(h.is_empty())

    print("\nPDF - get_min example 1")
    print("-----------------------")
    h = MinHeap(['fish', 'bird'])
    print(h)
    print(h.get_min(), h.get_min())

    print("\nPDF - remove_min example 1")
    print("--------------------------")
    h = MinHeap([1, 10, 2, 9, 3, 8, 4, 7, 5, 6])
    while not h.is_empty() and h.is_empty() is not None:
        print(h, end=' ')
        print(h.remove_min())

    print("\nPDF - build_heap example 1")
    print("--------------------------")
    da = DynamicArray([100, 20, 6, 200, 90, 150, 300])
    h = MinHeap(['zebra', 'apple'])
    print(h)
    h.build_heap(da)
    print(h)

    print("--------------------------")
    print("Inserting 500 into input DA:")
    da[0] = 500
    print(da)

    print("Your MinHeap:")
    print(h)
    if h.get_min() == 500:
        print("Error: input array and heap's underlying DA reference the same object in memory")

    print("\nPDF - size example 1")
    print("--------------------")
    h = MinHeap([100, 20, 6, 200, 90, 150, 300])
    print(h.size())

    print("\nPDF - size example 2")
    print("--------------------")
    h = MinHeap([])
    print(h.size())

    print("\nPDF - clear example 1")
    print("---------------------")
    h = MinHeap(['monkey', 'zebra', 'elephant', 'horse', 'bear'])
    print(h)
    print(h.clear())
    print(h)

    print("\nPDF - heapsort example 1")
    print("------------------------")
    da = DynamicArray([100, 20, 6, 200, 90, 150, 300])
    print(f"Before: {da}")
    heapsort(da)
    print(f"After:  {da}")

    print("\nPDF - heapsort example 2")
    print("------------------------")
    da = DynamicArray(['monkey', 'zebra', 'elephant', 'horse', 'bear'])
    print(f"Before: {da}")
    heapsort(da)
    print(f"After:  {da}")

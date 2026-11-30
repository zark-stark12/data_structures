# Name: Felipe Zarco
# OSU Email: zarcoj@oregonstate.edu
# Course: CS261 - Data Structures
# Assignment: 6
# Due Date: 11/30/2026
# Description: HashMap OA

from a6_include import (DynamicArray, HashEntry,
                        hash_function_1, hash_function_2)

class HashMapIterator:
    """HashMapIterator object to help iterate through HashEntry values in the DynamicArray"""

    def __init__(self,
                 buckets: DynamicArray,
                 ):
        """class initialization method """
        self._buckets = buckets
        self._index = 0

    def __iter__(self) -> "HashMapIterator":
        """Return the iterator object"""
        return self

    def __next__(self) -> HashEntry:
        """class __next__ method to return the Hashentry"""
        # go through each bucket in the dynamic array
        while self._index < self._buckets.length():
            entry = self._buckets.get_at_index(self._index)
            self._index += 1
            # check if the entry is an object and that it is not a tombstone
            if entry and not entry.is_tombstone:
                return entry

        raise StopIteration
        



class HashMap:
    def __init__(self, capacity: int, function) -> None:
        """
        Initialize new HashMap that uses
        quadratic probing for collision resolution
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        self._buckets = DynamicArray()

        # capacity must be a prime number
        self._capacity = self._next_prime(capacity)
        for _ in range(self._capacity):
            self._buckets.append(None)

        self._hash_function = function
        self._size = 0

    def __str__(self) -> str:
        """
        Override string method to provide more readable output
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        out = ''
        for i in range(self._buckets.length()):
            out += str(i) + ': ' + str(self._buckets[i]) + '\n'
        return out

    def _next_prime(self, capacity: int) -> int:
        """
        Increment from given number to find the closest prime number
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        if capacity % 2 == 0:
            capacity += 1

        while not self._is_prime(capacity):
            capacity += 2

        return capacity

    @staticmethod
    def _is_prime(capacity: int) -> bool:
        """
        Determine if given integer is a prime number and return boolean
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        if capacity == 2 or capacity == 3:
            return True

        if capacity == 1 or capacity % 2 == 0:
            return False

        factor = 3
        while factor ** 2 <= capacity:
            if capacity % factor == 0:
                return False
            factor += 2

        return True

    def get_size(self) -> int:
        """
        Return size of map
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        return self._size

    def get_capacity(self) -> int:
        """
        Return capacity of map
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        return self._capacity

    # ------------------------------------------------------------------ #

    def put(self, key: str, value: object) -> None:
        """
        class function put
        
        The function helps put the key and value within the HashMap utilizing the given Hash Function in the object
        when initialized.

        The key and value are stored in a DynamicArray as a HashEntry object

        Args:
            key (str)
            value (object)

        Return:
            None
        """
        if self.table_load() >= 0.5:
            # Genereate new capacity based on the next prime value of the current capacity
            new_cap = self.get_capacity() * 2
            self.resize_table(new_cap)
        hash_key = self._hash_function(key) # The Hash Value
        hash_idx = hash_key % self.get_capacity() # The Hash Index
        entry = self._buckets.get_at_index(hash_idx)
        # Get the node if the key exists
        # Update the node object in place
        j = 0
        tomb_idx = None
        cap = self.get_capacity()
        while j < cap:
            hash_idx = (hash_key + j ** 2) % self.get_capacity() # The Hash Index
            entry = self._buckets.get_at_index(hash_idx)
            if entry is None:
                insert_idx = tomb_idx if tomb_idx is not None else hash_idx
                self._buckets.set_at_index(insert_idx, HashEntry(key, value))
                self._size += 1
                return

            if entry.is_tombstone:
                # This allows us to track the first tombstone only
                if tomb_idx is None:
                    tomb_idx = hash_idx
            elif entry.key == key:
                # If we have found the same key, we will overwrite the entry of that key
                entry.value = value
                return
            
            j += 1
        # If we go through the whole while loop, and we have a tombstone but 
        # no empty entries, we will overwrite the first tombstone we found
        if tomb_idx is not None:
            self._buckets.set_at_index(tomb_idx, HashEntry(key, value))
            self._size += 1

    def resize_table(self, new_capacity: int) -> None:
        """
        class function resize_table
        
        Function resizes the hashmap table up based on the new capacity input.
        The table is resized to a prime integer.

        Args:
            new_capacity (int): new capacity to reset the size of the table to

        Return:
            None
        """
        # Do nothing is new capacity is less than the size
        if new_capacity < self._size:
            return

        if not self._is_prime(new_capacity):
            new_capacity = self._next_prime(new_capacity)

        while new_capacity < self._size:
            new_capacity = self._next_prime(new_capacity * 2)

        # create new Dynamic array to copy the elements of the table over
        new_buckets = DynamicArray()
        old_buckets = self._buckets
        for _ in range(new_capacity):
            # append None for empty index value instead of LinkedList
            new_buckets.append(None)
        # re initialize size to 0 before using put method again
        self._buckets = new_buckets
        self._capacity = new_capacity
        self._size = 0
        for ix in range(old_buckets.length()):
            #Rehash the index from the old buckets for each hash entry
            entry = old_buckets.get_at_index(ix)
            # Ignore any tombstones when resizing as they're dead to us
            if entry is not None and not entry.is_tombstone:
                # we put the values into our new buckets now
                self.put(entry.key, entry.value)
        return

    def table_load(self) -> float:
        """
        class function table_load
        
        This function calculates the load factor of the table given the number of buckets
        and the number of elements or the size of the hashmap.

        Args:
            None

        Return:
            float number of the table load factor
        """
        # total elements
        n = self.get_size()
        # total buckets
        cap = self.get_capacity()
        m = cap if cap != 0 else 1 # Division error capture to ensure no division by 0
        # load_factor
        return n / m

    def empty_buckets(self) -> int:
        """
        class function empty_buckets

        Returns the total empty buckets available within the HashMap

        Args:
            None

        Return:
            int of the total number of empty buckets
        """
        total_empty_buckets = 0
        for ix in range(self._buckets.length()):
            entry = self._buckets.get_at_index(ix)
            total_empty_buckets += 1 if not entry or entry.is_tombstone == True else 0
        return total_empty_buckets

    def get(self, key: str) -> object:
        """
        class function get
        
        returns the value of the key within the given HashMap

        Args:
            key (str): key for the given value

        Return:
            python object value if it exists otherwise None
        """
        cap = self.get_capacity()
        j = 0
        hash_key = self._hash_function(key)
        while j < cap:
            hash_idx = (hash_key + j ** 2) % cap # The Hash Index
            entry = self._buckets.get_at_index(hash_idx)
            if entry:
                if entry.key == key and not entry.is_tombstone:
                    return entry.value
            if entry is None:
                return

            j += 1
        return

    def contains_key(self, key: str) -> bool:
        """
        class function contains_key
        
        Return bool if the key exists within the given HashMap

        Args:
            key (str): key to search within the HashMap

        Return:
            bool if the key exists
        """
        if self._size == 0:
            return False
        
        cap = self.get_capacity()
        hash_key = self._hash_function(key)

        j = 0
        # Same idealogy as get however we return a boolean
        while j < cap:
            hash_idx = (hash_key + j ** 2) % cap
            entry = self._buckets.get_at_index(hash_idx)

            if entry:
                if entry.key == key and not entry.is_tombstone:
                    return True
            if entry is None:
                return False

            j+= 1
            
        return False

    def remove(self, key: str) -> None:
        """
        class function remove
        
        The function helps remove the key and value within the HashMap. If the key exists,
        then the value will be removed and the size will decrement

        Args:
            key (str): key to remove from the hashmap

        Return:
            None
        """
        if self._size == 0:
            return
        
        cap = self.get_capacity()
        j = 0
        hash_key = self._hash_function(key)
        while j < cap:
            hash_idx = (hash_key + j ** 2) % cap # The Hash Index
            entry = self._buckets.get_at_index(hash_idx)
            if entry:
                if entry.key == key and not entry.is_tombstone:
                    entry.is_tombstone = True
                    self._size -= 1
                    return
            if entry is None:
                return

            j += 1
        return

    def get_keys_and_values(self) -> DynamicArray:
        """
        class function get_keys_and_values
        
        Function that helps return the list of keys and values found within the HashMap as
        an array of tuples.

        Args:
            None

        Return:
            DynamicArray of tuples of each combination of keys and values found
        """
        kvs = DynamicArray()
        for ix in range(self.get_capacity()):
            entry = self._buckets.get_at_index(ix)
            if entry and not entry.is_tombstone:
                kvs.append((entry.key, entry.value))

        return kvs

    def clear(self) -> None:
        """
        class function clear
        
        This functions help reset the HashMap buckets
        """
        self._buckets = DynamicArray()
        self._size = 0
        for _ in range(self.get_capacity()):
            self._buckets.append(None)

    def __iter__(self) -> HashMapIterator:
        """
        HashMap internal iterator. Utilizes the HashMapIterator object
        """
        return HashMapIterator(self._buckets)

    # def __next__(self):
    #     """
    #     TODO: Write this implementation
    #     """
    #     entry = self._buckets.get_at_index(0)



# ------------------- BASIC TESTING ---------------------------------------- #


if __name__ == "__main__":

    print('\nPDF - put example 1')
    print('-------------------')
    m = HashMap(53, hash_function_1)
    for i in range(150):
        m.put('str' + str(i), i * 100)
        if i % 25 == 24:
            print(m.empty_buckets(), round(m.table_load(), 2), m.get_size(), m.get_capacity())

    print('\nPDF - put example 2')
    print('-------------------')
    m = HashMap(41, hash_function_2)
    for i in range(50):
        m.put('str' + str(i // 3), i * 100)
        if i % 10 == 9:
            print(m.empty_buckets(), round(m.table_load(), 2), m.get_size(), m.get_capacity())

    print('\nPDF - resize example 1')
    print('----------------------')
    m = HashMap(20, hash_function_1)
    m.put('key1', 10)
    print(m.get_size(), m.get_capacity(), m.get('key1'), m.contains_key('key1'))
    m.resize_table(30)
    print(m.get_size(), m.get_capacity(), m.get('key1'), m.contains_key('key1'))

    print('\nPDF - resize example 2')
    print('----------------------')
    m = HashMap(75, hash_function_2)
    keys = [i for i in range(25, 1000, 13)]
    for key in keys:
        m.put(str(key), key * 42)
    print(m.get_size(), m.get_capacity())

    for capacity in range(111, 1000, 117):
        m.resize_table(capacity)

        if m.table_load() > 0.5:
            print(f'Check that the load factor is acceptable after the call to resize_table().\n'
                  f'Your load factor is {round(m.table_load(), 2)} and should be less than or equal to 0.5')

        m.put('some key', 'some value')
        result = m.contains_key('some key')
        m.remove('some key')

        for key in keys:
            # all inserted keys must be present
            result &= m.contains_key(str(key))
            # NOT inserted keys must be absent
            result &= not m.contains_key(str(key + 1))
        print(capacity, result, m.get_size(), m.get_capacity(), round(m.table_load(), 2))

    print('\nPDF - table_load example 1')
    print('--------------------------')
    m = HashMap(101, hash_function_1)
    print(round(m.table_load(), 2))
    m.put('key1', 10)
    print(round(m.table_load(), 2))
    m.put('key2', 20)
    print(round(m.table_load(), 2))
    m.put('key1', 30)
    print(round(m.table_load(), 2))

    print('\nPDF - table_load example 2')
    print('--------------------------')
    m = HashMap(53, hash_function_1)
    for i in range(50):
        m.put('key' + str(i), i * 100)
        if i % 10 == 0:
            print(round(m.table_load(), 2), m.get_size(), m.get_capacity())

    print('\nPDF - empty_buckets example 1')
    print('-----------------------------')
    m = HashMap(101, hash_function_1)
    print(m.empty_buckets(), m.get_size(), m.get_capacity())
    m.put('key1', 10)
    print(m.empty_buckets(), m.get_size(), m.get_capacity())
    m.put('key2', 20)
    print(m.empty_buckets(), m.get_size(), m.get_capacity())
    m.put('key1', 30)
    print(m.empty_buckets(), m.get_size(), m.get_capacity())
    m.put('key4', 40)
    print(m.empty_buckets(), m.get_size(), m.get_capacity())

    print('\nPDF - empty_buckets example 2')
    print('-----------------------------')
    m = HashMap(53, hash_function_1)
    for i in range(150):
        m.put('key' + str(i), i * 100)
        if i % 30 == 0:
            print(m.empty_buckets(), m.get_size(), m.get_capacity())

    print('\nPDF - get example 1')
    print('-------------------')
    m = HashMap(31, hash_function_1)
    print(m.get('key'))
    m.put('key1', 10)
    print(m.get('key1'))

    print('\nPDF - get example 2')
    print('-------------------')
    m = HashMap(151, hash_function_2)
    for i in range(200, 300, 7):
        m.put(str(i), i * 10)
    print(m.get_size(), m.get_capacity())
    for i in range(200, 300, 21):
        print(i, m.get(str(i)), m.get(str(i)) == i * 10)
        print(i + 1, m.get(str(i + 1)), m.get(str(i + 1)) == (i + 1) * 10)

    print('\nPDF - contains_key example 1')
    print('----------------------------')
    m = HashMap(11, hash_function_1)
    print(m.contains_key('key1'))
    m.put('key1', 10)
    m.put('key2', 20)
    m.put('key3', 30)
    print(m.contains_key('key1'))
    print(m.contains_key('key4'))
    print(m.contains_key('key2'))
    print(m.contains_key('key3'))
    m.remove('key3')
    print(m.contains_key('key3'))

    print('\nPDF - contains_key example 2')
    print('----------------------------')
    m = HashMap(79, hash_function_2)
    keys = [i for i in range(1, 1000, 20)]
    for key in keys:
        m.put(str(key), key * 42)
    print(m.get_size(), m.get_capacity())
    result = True
    for key in keys:
        # all inserted keys must be present
        result &= m.contains_key(str(key))
        # NOT inserted keys must be absent
        result &= not m.contains_key(str(key + 1))
    print(result)

    print('\nPDF - remove example 1')
    print('----------------------')
    m = HashMap(53, hash_function_1)
    print(m.get('key1'))
    m.put('key1', 10)
    print(m.get('key1'))
    m.remove('key1')
    print(m.get('key1'))
    m.remove('key4')

    print('\nPDF - get_keys_and_values example 1')
    print('------------------------')
    m = HashMap(11, hash_function_2)
    for i in range(1, 6):
        m.put(str(i), str(i * 10))
    print(m.get_keys_and_values())

    m.resize_table(2)
    print(m.get_keys_and_values())

    m.put('20', '200')
    m.remove('1')
    m.resize_table(12)
    print(m.get_keys_and_values())

    print('\nPDF - clear example 1')
    print('---------------------')
    m = HashMap(101, hash_function_1)
    print(m.get_size(), m.get_capacity())
    m.put('key1', 10)
    m.put('key2', 20)
    m.put('key1', 30)
    print(m.get_size(), m.get_capacity())
    m.clear()
    print(m.get_size(), m.get_capacity())

    print('\nPDF - clear example 2')
    print('---------------------')
    m = HashMap(53, hash_function_1)
    print(m.get_size(), m.get_capacity())
    m.put('key1', 10)
    print(m.get_size(), m.get_capacity())
    m.put('key2', 20)
    print(m.get_size(), m.get_capacity())
    m.resize_table(100)
    print(m.get_size(), m.get_capacity())
    m.clear()
    print(m.get_size(), m.get_capacity())

    print('\nPDF - __iter__(), __next__() example 1')
    print('---------------------')
    m = HashMap(10, hash_function_1)
    for i in range(5):
        m.put(str(i), str(i * 10))
    print(m)
    for item in m:
        print('K:', item.key, 'V:', item.value)

    print('\nPDF - __iter__(), __next__() example 2')
    print('---------------------')
    m = HashMap(10, hash_function_2)
    for i in range(5):
        m.put(str(i), str(i * 24))
    m.remove('0')
    m.remove('4')
    print(m)
    for item in m:
        print('K:', item.key, 'V:', item.value)

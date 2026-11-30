# Name: Felipe Zarco
# OSU Email: zarcoj@oregonstate.edu
# Course: CS261 - Data Structures
# Assignment: 6
# Due Date: 11/30/2026
# Description:


from a6_include import (DynamicArray, LinkedList,
                        hash_function_1, hash_function_2)


class HashMap:
    def __init__(self,
                 capacity: int = 11,
                 function: callable = hash_function_1) -> None:
        """
        Initialize new HashMap that uses
        separate chaining for collision resolution
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        self._buckets = DynamicArray()

        # capacity must be a prime number
        self._capacity = self._next_prime(capacity)
        for _ in range(self._capacity):
            self._buckets.append(LinkedList())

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
        Increment from given number and the find the closest prime number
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

        The key and value are stored in a LinkedList singly linked node.

        Args:
            key (str)
            value (object)

        Return:
            None
        """
        # First check load factor to resize
        if self.table_load() >= 1:
             # Genereate new capacity based on the next prime value of the current capacity
             new_cap = self.get_capacity() * 2
             self.resize_table(new_cap)
        hash_key = self._hash_function(key) # The Hash Value
        hash_idx = hash_key % self.get_capacity() # The Hash Index
        ll = self._buckets.get_at_index(hash_idx)
        # Get the node if the key exists
        node = ll.contains(key)
        # Update the node object in place
        if node:
            node.value = value
            self._buckets.set_at_index(hash_idx, ll)
        else:
            # Insert the value 
            ll.insert(key, value)
            self._buckets.set_at_index(hash_idx, ll)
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
        if new_capacity < 1:
            return

        if not self._is_prime(new_capacity):
            new_capacity = self._next_prime(new_capacity)

        while new_capacity < self._size:
            new_capacity = self._next_prime(new_capacity * 2)

        # create new Dynamic array to copy the elements of the table over
        new_buckets = DynamicArray()
        for _ in range(new_capacity):
            new_buckets.append(LinkedList())
        
        for ix in range(self._buckets.length()):
            #Rehash the index from the old buckets
            # use lnkedlistiterator
            for node in self._buckets.get_at_index(ix):
                # Here we calculate the new hash index
                idx = self._hash_function(node.key) % new_capacity
                new_buckets.get_at_index(idx).insert(node.key, node.value)

        # Overwrite current table with new table
        self._buckets = new_buckets
        self._capacity = new_capacity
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
            bucket = self._buckets.get_at_index(ix)
            total_empty_buckets += 1 if bucket.length() == 0 else 0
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
        hash_idx = self._hash_function(key) % self.get_capacity()
        ll = self._buckets.get_at_index(hash_idx)
        node = ll.contains(key)
        if node:
            return node.value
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
        # Utilize get function to return if it is None or not
        hash_idx = self._hash_function(key) % self.get_capacity()
        ll = self._buckets.get_at_index (hash_idx)
        return ll.contains(key) is not None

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
        idx = self._hash_function(key) % self.get_capacity()
        bucket = self._buckets.get_at_index(idx)
        if bucket.contains(key):
            bucket.remove(key)
            self._size -= 1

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
            bucket = self._buckets.get_at_index(ix)
            for node in bucket:
                kvs.append((node.key, node.value))

        return kvs

    def clear(self) -> None:
        """
        class function clear

        This functions help reset the HashMap buckets
        """
        self._buckets = DynamicArray()
        self._size = 0
        for _ in range(self.get_capacity()):
            self._buckets.append(LinkedList())


def find_mode(da: DynamicArray) -> tuple[DynamicArray, int]:
    """
    find_mode function

    This standalone function takes a DynamicArray as input and finds the mode
    or frequency of the DynamicArray.

    Args:
        da (DynamicArray): array of values to calculate the mode from

    Return:
        tuple[DynamicArray, int] of the array of value(s) found and their mode / frequency
    """
    # if you'd like to use a hash map,
    # use this instance of your Separate Chaining HashMap
    counter = HashMap() # Use this to store the counts for the given value
    returnArray = DynamicArray()
    mode = 0
    for ix in range(da.length()):
        val = da.get_at_index(ix)
        key=str(val)
        count_at_key = counter.get(key) # If not in the HashMap will return None
        new_count = 1 + count_at_key if count_at_key else 1
        counter.put(key, new_count)

        if new_count > mode:
            mode = new_count
            # Reset the DynamicArray tracker since we found a new mode / max
            returnArray = DynamicArray()
            returnArray.append(val)
        elif new_count == mode:
            # Since found a matching count, append value to array
            returnArray.append(val) 

    return returnArray, mode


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
    keys = [i for i in range(1, 1000, 13)]
    for key in keys:
        m.put(str(key), key * 42)
    print(m.get_size(), m.get_capacity())

    for capacity in range(111, 1000, 117):
        m.resize_table(capacity)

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
    m = HashMap(53, hash_function_1)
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

    m.put('20', '200')
    m.remove('1')
    m.resize_table(2)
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

    print('\nPDF - find_mode example 1')
    print('-----------------------------')
    da = DynamicArray(['apple', 'apple', 'grape', 'melon', 'peach'])
    mode, frequency = find_mode(da)
    print(f'Input: {da}\nMode : {mode}, Frequency: {frequency}')

    print('\nPDF - find_mode example 2')
    print('-----------------------------')
    test_cases = (
        ['Arch', 'Manjaro', 'Manjaro', 'Mint', 'Mint', 'Mint', 'Ubuntu', 'Ubuntu', 'Ubuntu'],
        ['one', 'two', 'three', 'four', 'five'],
        ['2', '4', '2', '6', '8', '4', '1', '3', '4', '5', '7', '3', '3', '2']
    )

    for case in test_cases:
        da = DynamicArray(case)
        mode, frequency = find_mode(da)
        print(f'Input: {da}\nMode : {mode}, Frequency: {frequency}\n')

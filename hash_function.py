import os

# Simple Hash Function
def simple_hash(key):
    """
    Converts key to string, sums ASCII values of each character,
    and returns modulo 10 to get a hash value between 0 and 9.
    """
    key_str = str(key)
    ascii_sum = sum(ord(char) for char in key_str)
    return ascii_sum % 10


# Hash a List of Keys
keys = [
    'harry', 'hermione', 'ron', 'dumbledore', 'voldemort',
    'snape', 'draco', 'luna', 'neville', 'sirius'
]

print("Key-Hash Pairs: ")
for key in keys:
    print(f"{key}: {simple_hash(key)}")


# Observe Collisions
print("\nCollision Analysis: ")
hash_map = {}
for key in keys:
    h = simple_hash(key)
    if h in hash_map:
        print(f"Collision: '{key}' and '{hash_map[h]}' both hash to {h}")
    else:
        hash_map[h] = key


# Collision Handling with Chaining
class Node:
    """Represents a key-value pair node in a linked list."""
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None


class HashTable:
    """Hash table that handles collisions using chaining."""
    
    def __init__(self, size=10):
        self.size = size
        self.table = [None] * self.size

    def hash(self, key):
        key_str = str(key)
        ascii_sum = sum(ord(char) for char in key_str)
        return ascii_sum % self.size

    def insert(self, key, value):
        index = self.hash(key)
        new_node = Node(key, value)
        if self.table[index] is None:
            self.table[index] = new_node
        else:
            # add to end of linked list
            current = self.table[index]
            while current.next:
                current = current.next
            current.next = new_node

    def search(self, key):
        index = self.hash(key)
        current = self.table[index]
        while current:
            if current.key == key:
                return current.value
            current = current.next
        return None


print("\nHash Table with Chaining: ")
ht = HashTable()

# Insert each key with its length as the value
for key in keys:
    ht.insert(key, len(key))

# Search and print each key-value pair
for key in keys:
    print(f"{key}: {ht.search(key)}")


# Fixed-Size Output with Salting (8-char hex string)
def salted_hash(key, salt):
    """
    Takes a key and salt, concatenates them, sums ASCII values,
    and returns an 8-character hexadecimal string.
    """
    combined = str(key) + str(salt)
    ascii_sum = sum(ord(char) for char in combined)
    # Format as 8-character hex string, padded with zeros if necessary
    return format(ascii_sum % (16**8), '08x')


# Explore and Validate Salting
print("\nSalted Hash Values: ")
for key in keys:
    # Generate a random salt using os.urandom()
    salt = os.urandom(16).hex()
    hashed = salted_hash(key, salt)
    print(f"{key} (salt={salt}): {hashed}")

print("\nSame Key, Different Salts: ")
# Demonstrating that the same key produces different hashes with different salts
for i in range(3):
    salt = os.urandom(16).hex()
    print(f"harry (salt={salt}): {salted_hash('harry', salt)}")
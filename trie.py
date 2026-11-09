from exceptions import InvalidKeyError


class Node:
    """Represents a node in the trie."""

    def __init__(self):
        self.children = {}
        self.objects = {}


class Trie:
    """Stores objects using words and their prefixes."""

    def __init__(self):
        self.root = Node()

    def validate_key(self, key):
        """Check whether a key is valid."""

        if not isinstance(key, str):
            raise InvalidKeyError("key must be a string")

        if not key.strip():
            raise InvalidKeyError("key cannot be empty")

        if any(char.isspace() and char != " " for char in key):
            raise InvalidKeyError("key can only contain normal spaces")

        if key != key.strip() or "  " in key:
            raise InvalidKeyError("key cannot have extra spaces")

    def insert(self, key, obj):
        """Insert every word in the key into the trie."""

        self.validate_key(key)

        words = key.split(" ")

        for word in words:
            current = self.root

            for char in word:
                if char not in current.children:
                    current.children[char] = Node()

                current = current.children[char]

            # store the object only once at this node
            current.objects[id(obj)] = obj

    def search_by_prefix(self, prefix):
        """Find objects whose words start with the given prefix."""

        if not isinstance(prefix, str):
            raise InvalidKeyError("prefix must be a string")

        if " " in prefix:
            return []

        current = self.root

        # find the node corresponding to the prefix
        for char in prefix:
            if char not in current.children:
                return []

            current = current.children[char]

        results = []
        seen = set()

        # search the subtree using depth-first search
        stack = [current]

        while stack:
            node = stack.pop()

            # collect objects stored at the current node
            for object_id, obj in node.objects.items():
                if object_id not in seen:
                    seen.add(object_id)
                    results.append(obj)

            # visit children in insertion order
            children = list(node.children.values())

            for child in reversed(children):
                stack.append(child)

        return results

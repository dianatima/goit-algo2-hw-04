class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
        self.value = None

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def put(self, key: str, value=None):
        """Додає слово в Trie"""
        node = self.root
        for ch in key:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True
        node.value = value

    def get(self, key: str):
        """Повертає value за ключем або None"""
        node = self.root
        for ch in key:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node.value if node.is_end else None

    def _collect(self, node, prefix, words):
        """Рекурсивно збирає всі слова з поточного вузла"""
        if node.is_end:
            words.append(prefix)
        for ch, nxt in node.children.items():
            self._collect(nxt, prefix + ch, words)

    def keys_with_prefix(self, prefix: str):
        """Повертає всі слова з даним префіксом"""
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return []
            node = node.children[ch]
        words = []
        self._collect(node, prefix, words)
        return words


class Homework(Trie):
    def count_words_with_suffix(self, pattern) -> int:
        """
        Підрахунок кількості слів, що закінчуються на заданий шаблон (суфікс).
        Враховує регістр.
        """
        if not isinstance(pattern, str):
            raise TypeError("Параметр pattern має бути рядком")

        words = self.keys_with_prefix("")
        if not words:
            return 0

        return sum(1 for word in words if word.endswith(pattern))

    def has_prefix(self, prefix) -> bool:
        """
        Перевіряє, чи існує хоча б одне слово з заданим префіксом.
        """
        if not isinstance(prefix, str):
            raise TypeError("Параметр prefix має бути рядком")

        return len(self.keys_with_prefix(prefix)) > 0


# Тести
if __name__ == "__main__":
    trie = Homework()
    words = ["apple", "application", "banana", "cat"]
    for i, word in enumerate(words):
        trie.put(word, i)

    # Перевірка кількості слів, що закінчуються на заданий суфікс
    assert trie.count_words_with_suffix("e") == 1     # apple
    assert trie.count_words_with_suffix("ion") == 1   # application
    assert trie.count_words_with_suffix("a") == 1     # banana
    assert trie.count_words_with_suffix("at") == 1    # cat

    # Перевірка наявності префікса
    assert trie.has_prefix("app") == True   # apple, application
    assert trie.has_prefix("bat") == False
    assert trie.has_prefix("ban") == True   # banana
    assert trie.has_prefix("ca") == True    # cat

    print("Усі тести пройдено успішно!")

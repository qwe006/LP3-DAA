import heapq
class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None
    def __lt__(self, other):
        return self.freq < other.freq
def huffman_encoding(chars_freq):
    heap = [Node(char, freq) for char, freq in chars_freq.items()]
    heapq.heapify(heap)
    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        merged = Node(None, left.freq + right.freq)
        merged.left = left
        merged.right = right
        heapq.heappush(heap, merged)
    root = heap[0]
    codes = {}
    def generate_codes(node, current_code):
        if node is None:
            return
        if node.char is not None:
            codes[node.char] = current_code
            return
        generate_codes(node.left, current_code + "0")
        generate_codes(node.right, current_code + "1")
    generate_codes(root, "")
    return codes
if __name__ == "__main__":
    chars_freq = {}
    n = int(input("Enter number of characters: "))
    for _ in range(n):
        char = input("Enter character: ")
        freq = int(input(f"Enter frequency of '{char}': "))
        chars_freq[char] = freq
    codes = huffman_encoding(chars_freq)
    before_size = sum(freq * 8 for freq in chars_freq.values())
    after_size = sum(len(codes[ch]) * freq for ch, freq in chars_freq.items())
    print("\nCharacter | Frequency | Huffman Code | Code Size")
    print("-" * 45)
    for ch in sorted(chars_freq):
        print(f"{ch:^9} | {chars_freq[ch]:^9} | {codes[ch]:^12} | {len(codes[ch]):^9}")
    print("\nSize of string before encoding: ", before_size, "bits")
    print("Number of bits after encoding: ", after_size, "bits")
    
#output
# Enter number of characters: 7
# Enter character: a
# Enter frequency of 'a': 10
# Enter character: e
# Enter frequency of 'e': 15
# Enter character: i
# Enter frequency of 'i': 12
# Enter character: o
# Enter frequency of 'o': 3
# Enter character: u
# Enter frequency of 'u': 4
# Enter character: s
# Enter frequency of 's': 13
# Enter character: t
# Enter frequency of 't': 1

# Character | Frequency | Huffman Code | Code Size
# ---------------------------------------------
#     a     |     10     |     111      |     3
#     e     |     15     |     10       |     2
#     i     |     12     |     00       |     2
#     o     |      3     |    11011     |     5
#     s     |     13     |     01       |     2
#     t     |      1     |    11010     |     5
#     u     |      4     |    1100      |     4

# Size of string before encoding:  464 bits
# Number of bits after encoding:  146 bits

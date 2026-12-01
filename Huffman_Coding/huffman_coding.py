import heapq


# Create a node for the Huffman Tree
class Node:
    def __init__(self, symbol, frequency):
        self.symbol = symbol
        self.frequency = frequency
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.frequency < other.frequency


# Build the Huffman Tree
def build_huffman_tree(symbols, frequencies):
    priority_queue = []

    # Create a node for each symbol
    for symbol, frequency in zip(symbols, frequencies):
        node = Node(symbol, frequency)
        heapq.heappush(priority_queue, node)

    # Combine the two smallest frequencies
    while len(priority_queue) > 1:
        left = heapq.heappop(priority_queue)
        right = heapq.heappop(priority_queue)

        # Create a parent node
        merged = Node(None, left.frequency + right.frequency)
        merged.left = left
        merged.right = right

        heapq.heappush(priority_queue, merged)

    return heapq.heappop(priority_queue)


# Generate Huffman Codes
def generate_codes(root, current_code="", codes=None):
    if codes is None:
        codes = {}

    # If we reach a symbol, save its code
    if root.symbol is not None:
        codes[root.symbol] = current_code
        return codes

    # Left branch = 0, Right branch = 1
    generate_codes(root.left, current_code + "0", codes)
    generate_codes(root.right, current_code + "1", codes)

    return codes


# Main Program
def main():
    symbols = ['a', 'b', 'c', 'd', 'e']
    frequencies = [2, 4, 8, 16, 16]

    # Build the tree
    root = build_huffman_tree(symbols, frequencies)

    # Generate codes
    huffman_codes = generate_codes(root)

    print("===== HUFFMAN CODING =====")
    print("\nSymbol | Frequency | Huffman Code")
    print("--------------------------------")

    total_encoded_length = 0

    for symbol, frequency in zip(symbols, frequencies):
        code = huffman_codes[symbol]

        print(f"{symbol:^6} | {frequency:^9} | {code}")

        total_encoded_length += frequency * len(code)

    print("--------------------------------")
    print(f"Total encoded length: {total_encoded_length} bits")


if __name__ == "__main__":
    main()
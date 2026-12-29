documents = """
Students must maintain 80% attendance.
The examination fee is Rs. 2000.
Library timing is 9 AM to 5 PM.
Admission deadline is June 30.
Students need an identity card.
"""

chunk_sizes = [300, 500, 800, 1000]

top_k = 5

def split_documents(text, chunk_size):
    chunks = []

    for i in range(0, len(text), chunk_size):
        chunks.append(text[i:i + chunk_size])

    return chunks


for size in chunk_sizes:

    chunks = split_documents(documents, size)

    print("\nChunk Size:", size)
    print("Top K:", top_k)
    print("Number of Chunks:", len(chunks))

    for chunk in chunks:
        print(chunk)
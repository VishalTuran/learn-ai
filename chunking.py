import re

def recursive_chunk(text):
    paragraphs = text.split('\n\n')  # Split by paragraph
    chunks = []
    
    for paragraph in paragraphs:
        sentences = re.split(r'(?<=[.!?]) +', paragraph)  # Split by sentence
        for sentence in sentences:
            # Add smaller pieces if desired
            chunks.append(sentence.strip())  # Further splitting can be added here if necessary
            
    return chunks

# Example usage
text = "Artificial intelligence is evolving rapidly.\n\nIt has applications in various fields."
chunks = recursive_chunk(text)
print(chunks)
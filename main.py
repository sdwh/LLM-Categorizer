import ollama
import time

def categorize_language(text):
    """Use Ollama to categorize the language of the given text."""
    try:
        response = ollama.chat(
            model='qwen3:4b-instruct',
            messages=[
                {
                    'role': 'system',
                    'content': 'You are a language detection assistant. Reply with ONLY the language name (e.g., English, French, German, Spanish, Japanese, Chinese, etc.). No explanations, no punctuation, just the language name.'
                },
                {
                    'role': 'user',
                    'content': f'What language is this word or phrase? "{text}"'
                }
            ]
        )
        return response['message']['content'].strip()
    except Exception as e:
        return f"Error: {str(e)}"

def main():
    # Read input file
    start = time.time()
    with open('input.txt', 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    # Process each line
    results = []
    for i, line in enumerate(lines, 1):
        line = line.strip()
        if line:  # Skip empty lines
            print(f"Processing line {i}/{len(lines)}: {line}")
            language = categorize_language(line)
            results.append(f"{line} -> {language}")
            print(f"  Detected: {language}")
    
    # Write results to output file
    with open('output.txt', 'w', encoding='utf-8') as f:
        for result in results:
            f.write(result + '\n')
    
    print(f"\nDone! Results saved to output.txt")
    end = time.time()
    print(f"Total time taken: {end - start:.2f} seconds")

if __name__ == "__main__":
    main()

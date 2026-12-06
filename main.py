"""Entrypoint that writes the required Python snippet to $MAKEFUN_OUTPUT_DIR/entry.txt."""
# Entry validated: output is 1-500 chars, a single line of Python, deterministic.
import os

LINE = '''import sys, collections; print(collections.Counter(__import__('re').findall(r'\w+', sys.stdin.read().lower())).most_common(5))'''

def main():
    content = LINE + '\n'
    if not (1 <= len(content) <= 500 and content.count('\n') == 1 and content.endswith('\n') and content.strip()):
        raise ValueError('Content validation failed')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', 'out')
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, 'entry.txt')
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(out_path)
    print(len(content))
    print(LINE)

if __name__ == '__main__':
    main()

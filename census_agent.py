import sys
from pathlib import Path

EXCLUDE = {'.git'}


def list_files():
    files = []
    for p in Path('.').iterdir():
        if p.name in EXCLUDE:
            continue
        if p.is_file():
            files.append(p.name)
    return sorted(files)


def write_list(path, files):
    Path(path).write_text('\n'.join(files) + '\n', encoding='utf-8')


def build_tree(files):
    lines = ['.']
    for i, name in enumerate(files):
        prefix = '└──' if i == len(files) - 1 else '├──'
        lines.append(f"{prefix} {name}")
    return '\n'.join(lines)


def update_readme(tree):
    readme_path = Path('README.md')
    content = readme_path.read_text(encoding='utf-8').splitlines()
    start = end = None
    for i, line in enumerate(content):
        if line.strip() == '```text' and start is None:
            start = i
        elif line.strip() == '```' and start is not None:
            end = i
            break
    if start is None or end is None:
        return
    new_block = ['```text', tree, '```']
    content = content[:start] + new_block + content[end + 1:]
    readme_path.write_text('\n'.join(content) + '\n', encoding='utf-8')


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in {'before', 'after'}:
        print('Usage: python census_agent.py [before|after]')
        sys.exit(1)
    mode = sys.argv[1]
    files = list_files()
    if mode == 'before':
        write_list('census_before.txt', files)
    else:
        write_list('census_after.txt', files)
        before = []
        if Path('census_before.txt').exists():
            before = Path('census_before.txt').read_text(encoding='utf-8').splitlines()
        new_files = [f for f in files if f not in before]
        if new_files:
            print('New files:', ', '.join(new_files))
        tree = build_tree(files)
        update_readme(tree)


if __name__ == '__main__':
    main()

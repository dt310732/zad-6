import os

def print_tree(start_path: str) -> None:
    start_path = os.path.abspath(start_path)

    # Dla ścieżki bazowej poziom = 0
    base_depth = start_path.count(os.sep)

    first = True
    for root, dirs, files in os.walk(start_path):
        depth = root.count(os.sep) - base_depth
        indent = " " * depth

        folder_name = os.path.basename(root)
        if folder_name == "":
            folder_name = root  

        if first:
            print(f"[{folder_name}]")
            first = False
        else:
            print(f"{indent}[{folder_name}]")

        file_indent = " " * (depth + 1)
        for f in sorted(files):
            print(f"{file_indent}-{f}")

if __name__ == "__main__":
    path = input("Podaj ścieżkę do folderu: ").strip()
    print_tree(path)

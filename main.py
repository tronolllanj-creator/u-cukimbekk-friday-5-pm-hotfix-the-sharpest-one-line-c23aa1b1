import os

LINE = "Revert Friday deploy that took down prod"  # the entry: one sharp commit line


def main():
    # Determine the output directory from environment or default to /output
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    
    # Ensure the output directory exists
    os.makedirs(output_dir, exist_ok=True)
    
    # Define the path for entry.txt
    file_path = os.path.join(output_dir, 'entry.txt')
    
    # Write the exact line plus a trailing newline in UTF-8
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(LINE + '\n')


if __name__ == '__main__':
    main()

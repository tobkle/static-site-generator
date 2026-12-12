import sys
from os import listdir, makedirs, mkdir, path
from shutil import copy, rmtree

from block import markdown_to_html_node

STATIC_DIR = "./static"
PUBLIC_DIR = "./docs"
CONTENT_DIR = "./content"
TEMPLATE_PATH = "./src/template.html"


def copy_dir(source_dir: str, target_dir: str) -> None:
    if not path.exists(target_dir):
        mkdir(target_dir)

    for entry in listdir(source_dir):
        source = path.join(source_dir, entry)
        target = path.join(target_dir, entry)
        if path.isfile(source):
            print(f"copying file:      {source} -> {target}")
            copy(source, target)
        else:
            print(f"copying directory: {source} -> {target}")
            copy_dir(source, target)


def prepare_public_directory() -> bool:
    if not path.exists(STATIC_DIR):
        print(f"directory {STATIC_DIR} does not exist", file=sys.stderr)
        return False

    if path.exists(PUBLIC_DIR):
        print(f"deleting {PUBLIC_DIR}")
        rmtree(PUBLIC_DIR)

    copy_dir(STATIC_DIR, PUBLIC_DIR)
    return True

def extract_title(markdown: str) -> str:
    for line in markdown.split("\n"):
        line = line.strip()
        if line.startswith("# "):
            return line.removeprefix("# ").strip()
    raise ValueError("No title found")

def generate_page(from_path, template_path, dest_path, basepath):
    # Print a message like "Generating page from from_path to dest_path using template_path".
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    # Read the markdown file at from_path and store the contents in a variable.
    markdown = ""
    with open(path.join(from_path), encoding="utf-8") as f:
        markdown = f.read()

    # Read the template file at template_path and store the contents in a variable.
    template = ""
    with open(path.join(template_path), encoding="utf-8") as f:
        template = f.read()

    # Use your markdown_to_html_node function and .to_html() method to convert the markdown file to an HTML string.
    content = markdown_to_html_node(markdown).to_html()

    # Use the extract_title function to grab the title of the page.
    title = extract_title(markdown)

    # Replace the {{ Title }} and {{ Content }} placeholders in the template with the HTML and title you generated.
    template = template.replace("{{ Title }}", title)
    template = template.replace("{{ Content }}", content)
    template = template.replace('href="/"', f'href="{basepath}"')
    template = template.replace('src="/"', f'src="{basepath}"')

    # Write the new full HTML page to a file at dest_path. Be sure to create any necessary directories if they don't exist.
    makedirs(path.dirname(dest_path), exist_ok=True)
    with open(dest_path, "w", encoding="utf-8") as f:
        f.write(template)

def generate_pages_recursive(source_dir, template_path, target_dir, basepath):
    for entry in listdir(source_dir):
        source = path.join(source_dir, entry)
        target = path.join(target_dir, entry)
        if path.isfile(source):
            if not source.endswith(".md"):
                continue
            target = target.removesuffix(".md") + ".html"
            print(f"generating file:      {source} -> {target}")
            generate_page(source, template_path, target, basepath)
        else:
            print(f"generating dir :      {source} -> {target}")
            generate_pages_recursive(source, template_path, target, basepath)

def main() -> int:
    basepath = "/"
    if sys.argv[1] != "":
        basepath = sys.argv[1]
        print(f"basepath: {basepath}")

    if not prepare_public_directory():
        return 1

    generate_pages_recursive(CONTENT_DIR, TEMPLATE_PATH, PUBLIC_DIR, basepath)
    return 0


if __name__ == "__main__":
    sys.exit(main())

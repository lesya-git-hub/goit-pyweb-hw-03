import argparse
import shutil
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor


def copy_file(file_path: Path, output_dir: Path) -> None:
    extension = file_path.suffix[1:].lower()

    if not extension:
        extension = "no_extension"

    target_dir = output_dir / extension
    target_dir.mkdir(parents=True, exist_ok=True)

    target_file = target_dir / file_path.name
    shutil.copy2(file_path, target_file)


def process_directory(source_dir: Path, output_dir: Path) -> None:
    with ThreadPoolExecutor() as executor:
        for item in source_dir.rglob("*"):
            if item.is_file():
                executor.submit(copy_file, item, output_dir)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Sort files by extension using threads"
    )

    parser.add_argument(
        "source",
        type=str,
        help="Path to source directory"
    )

    parser.add_argument(
        "destination",
        type=str,
        nargs="?",
        default="dist",
        help="Path to destination directory. Default: dist"
    )

    args = parser.parse_args()

    source_dir = Path(args.source)
    output_dir = Path(args.destination)

    if not source_dir.exists():
        print(f"Source directory does not exist: {source_dir}")
        return

    if not source_dir.is_dir():
        print(f"Source path is not a directory: {source_dir}")
        return

    output_dir.mkdir(parents=True, exist_ok=True)

    process_directory(source_dir, output_dir)

    print("Files sorted successfully.")


if __name__ == "__main__":
    main()
import sys
import os
from pathlib import Path
from colorama import init, Fore, Style

init(autoreset=True)


def print_directory_structure(directory_path, prefix=""):
    try:
        items = sorted(Path(directory_path).iterdir(), key=lambda x: (x.is_file(), x.name.lower()))
        
        for item in items:
            if item.is_dir():
                print(f"{prefix}{Fore.BLUE}{item.name}/{Style.RESET_ALL}")
                print_directory_structure(item, prefix + "    ")
            else:
                print(f"{prefix}{Fore.GREEN}{item.name}{Style.RESET_ALL}")
                
    except PermissionError:
        print(f"{prefix}[Permission Denied]")
    except Exception as e:
        print(f"{prefix}[Error: {e}]")


def main(): 
    if len(sys.argv) != 2:
        print(f"{Fore.RED}Usage: python {sys.argv[0]} <directory_path>{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}Example: python {sys.argv[0]} /path/to/directory{Style.RESET_ALL}")
        sys.exit(1)
    
    directory_path = sys.argv[1]
    
    if not os.path.exists(directory_path):
        print(f"{Fore.RED}Error: Path '{directory_path}' does not exist.{Style.RESET_ALL}")
        sys.exit(1)
    
    if not os.path.isdir(directory_path):
        print(f"{Fore.RED}Error: '{directory_path}' is not a directory.{Style.RESET_ALL}")
        sys.exit(1)

    path_obj = Path(directory_path)
    
    print(f"{path_obj.name}/")
    
    print_directory_structure(path_obj)


if __name__ == "__main__":
    main()

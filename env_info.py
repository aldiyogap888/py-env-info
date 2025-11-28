# Print simple Python and OS environment info.
import sys, os, platform, pathlib

if __name__ == '__main__':
    print('Python', sys.version.replace('
', ' '))
    print('Executable:', sys.executable)
    print('Platform:', platform.platform())
    print('CWD:', pathlib.Path.cwd())
    print('HOME:', os.path.expanduser('~'))

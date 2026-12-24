# Source from the project root. All Python tools use only the standard library.
if [ ! -f my-venv/bin/activate ]; then
    /Users/nsh/.local/bin/uv venv --offline my-venv
fi
source my-venv/bin/activate

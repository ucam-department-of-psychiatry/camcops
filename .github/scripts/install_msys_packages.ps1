$ErrorActionPreference = "Stop"
echo "Installing msys packages..."
C:\tools\msys64\usr\bin\bash -l -c "pacman -S --noconfirm make diffutils awk mingw-w64-ucrt-x86_64-yasm"
echo "Done."

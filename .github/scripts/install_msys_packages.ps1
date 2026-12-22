$ErrorActionPreference = "Stop"
echo "Installing msys packages..."


C:\tools\msys64\usr\bin\bash -l -c "pacman -Ss yasm"
C:\tools\msys64\usr\bin\bash -l -c "pacman -Sl msys | grep yasm"
C:\tools\msys64\usr\bin\bash -l -c "pacman-conf --repo-list"

C:\tools\msys64\usr\bin\bash -l -c "pacman -Sy"
C:\tools\msys64\usr\bin\bash -l -c "pacman -S --noconfirm make yasm diffutils awk"
echo "Done."

@echo off
echo === Переименовываю все "ten" в "10" ===
cd /d "%~dp0"

ren "*_ten_of_wands.png" "*_10_of_wands.png"
ren "*_ten_of_cups.png" "*_10_of_cups.png"
ren "*_ten_of_swords.png" "*_10_of_swords.png"
ren "*_ten_of_pentacles.png" "*_10_of_pentacles.png"

echo === Готово! ===
pause

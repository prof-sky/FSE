# Aufgabe 2: Smart Pointer und AddressSanitizer

Ein Speicherleck wird sichtbar gemacht und mit RAII behoben.

## Ablauf (Terminal in bwJupyter)

1. Übersetzen und starten, AddressSanitizer meldet ein Leck:

   ```bash
   g++ -std=c++17 -fsanitize=address -g main.cpp -o main && ./main
   ```

2. In `main.cpp` den rohen Zeiger durch `std::make_unique` ersetzen.
3. Erneut übersetzen und starten, bis AddressSanitizer kein Leck mehr meldet.

## Frage

Warum ist ein Leck in einem 24/7-Dienst auf einem Edge-Gerät kritisch?

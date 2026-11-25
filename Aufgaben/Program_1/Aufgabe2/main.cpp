#include <iostream>
#include <memory>

int main() {
    // TODO: Zeiger durch std::make_unique ersetzen
    int* ptr = new int(42);
    std::cout << "Wert: " << *ptr << "\n";
    return 0;
}

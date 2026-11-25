#include <iostream>

int main(int argc, char* argv[]) {
    double sum = 0.0;
    for (int i = 1; i < argc; ++i) {
        double x = std::stod(argv[i]);
        sum += x * x;
    }
    std::cout << sum << "\n";
    return 0;
}

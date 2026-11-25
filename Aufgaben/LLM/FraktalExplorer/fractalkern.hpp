#ifndef FRACTALKERN_HPP
#define FRACTALKERN_HPP

#include <complex>
#include <cstdint>
#include <string>
#include <vector>

constexpr const char* FORMEL_MANDELBROT = "mandelbrot";
constexpr const char* FORMEL_JULIA = "julia";

struct KernEingabe {
    std::string formel = FORMEL_MANDELBROT;
    int grad = 2;
    std::complex<double> julia_c = {0.0, 0.0};
    std::complex<double> mitte = {-0.5, 0.0};
    double breite = 3.0;
    int pixel_breite = 800;
    int pixel_hoehe = 600;
    int max_iter = 200;
};

/// Prüft die Eingabe und wirft std::invalid_argument mit fachlicher Meldung.
void eingabe_pruefen(const KernEingabe& eingabe);

/// Berechnet das Fluchtfeld: Wert je Pixel ist die Schrittzahl der Flucht.
std::vector<std::uint16_t> berechne(const KernEingabe& eingabe);

#endif  // FRACTALKERN_HPP

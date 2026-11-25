#include <nanobind/nanobind.h>
#include <nanobind/ndarray.h>
#include <nanobind/stl/complex.h>
#include <nanobind/stl/string.h>

#include <complex>
#include <cstdint>
#include <vector>

#include "fractalkern.hpp"

namespace nb = nanobind;

namespace {

/// Ruft den Kern auf und gibt das Feld ohne Kopie als NumPy-Array zurück.
nb::ndarray<nb::numpy, std::uint16_t> berechne_feld(
    const std::string& formel, int grad, std::complex<double> julia_c,
    std::complex<double> mitte, double breite, int pixel_breite, int pixel_hoehe,
    int max_iter) {
    const KernEingabe eingabe{formel,  grad,         julia_c,     mitte,
                              breite,  pixel_breite, pixel_hoehe, max_iter};

    auto* feld = new std::vector<std::uint16_t>(berechne(eingabe));

    const std::size_t form[2] = {static_cast<std::size_t>(pixel_hoehe),
                                 static_cast<std::size_t>(pixel_breite)};

    return nb::ndarray<nb::numpy, std::uint16_t>(
        feld->data(), 2, form,
        nb::capsule(feld, [](void* zeiger) noexcept {
            delete static_cast<std::vector<std::uint16_t>*>(zeiger);
        }));
}

}  // namespace

NB_MODULE(fractalkern, m) {
    m.doc() = "Parametrischer Fluchtkern des Fraktal-Explorers";

    m.def("berechne", &berechne_feld, nb::arg("formel") = FORMEL_MANDELBROT,
          nb::arg("grad") = 2, nb::arg("julia_c") = std::complex<double>(0.0, 0.0),
          nb::arg("mitte") = std::complex<double>(-0.5, 0.0), nb::arg("breite") = 3.0,
          nb::arg("pixel_breite") = 800, nb::arg("pixel_hoehe") = 600,
          nb::arg("max_iter") = 200,
          "Liefert das Fluchtfeld als Feld (pixel_hoehe, pixel_breite) mit uint16.");
}

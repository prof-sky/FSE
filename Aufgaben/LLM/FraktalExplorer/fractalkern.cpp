#include "fractalkern.hpp"

#include <cmath>
#include <stdexcept>

namespace {

using Komplex = std::complex<double>;

constexpr double FLUCHTRADIUS = 2.0;

// TODO: Fluchtiteration nach SPEC.md Abschnitt 1.
//   Beginnend mit "start" wird z_(n+1) = z^p + c wiederholt, wobei p dem Grad
//   und c der Konstanten entspricht. Sobald der Betrag von z den Fluchtradius
//   überschreitet, ist die Zahl der bisherigen Schritte das Ergebnis. Wird die
//   Flucht bis "max_iter" nicht erreicht, ist "max_iter" das Ergebnis.
[[maybe_unused]] std::uint16_t fluchtschritte([[maybe_unused]] Komplex start,
                             [[maybe_unused]] Komplex konstante,
                             [[maybe_unused]] int grad,
                             [[maybe_unused]] int max_iter) {
    throw std::logic_error("TODO: fluchtschritte");
}

// TODO: Pixel auf die komplexe Ebene abbilden (SPEC.md Abschnitt 2).
//   hoehe = breite * pixel_hoehe / pixel_breite
//   real  = mitte.real + (spalte / (pixel_breite - 1) - 0.5) * breite
//   imag  = mitte.imag + (zeile  / (pixel_hoehe  - 1) - 0.5) * hoehe
[[maybe_unused]] Komplex bildpunkt([[maybe_unused]] const KernEingabe& eingabe,
                  [[maybe_unused]] int spalte, [[maybe_unused]] int zeile) {
    throw std::logic_error("TODO: bildpunkt");
}

}  // namespace

// TODO: Eingabe nach SPEC.md Abschnitt 4 prüfen.
//   Bei jedem Verstoß wird std::invalid_argument mit der dort genannten
//   fachlichen Meldung geworfen.
void eingabe_pruefen([[maybe_unused]] const KernEingabe& eingabe) {
    throw std::logic_error("TODO: eingabe_pruefen");
}

// TODO: Prüfen und das Feld füllen.
//   Je Pixel wird die Fluchtiteration ausgeführt. Bei der Mandelbrot-Formel
//   ist der Startwert 0 und die Konstante der Bildpunkt; bei der Julia-Formel
//   ist der Bildpunkt der Startwert und julia_c die Konstante. Das Ergebnis
//   liegt zeilenweise vor: Lage = zeile * pixel_breite + spalte.
std::vector<std::uint16_t> berechne([[maybe_unused]] const KernEingabe& eingabe) {
    throw std::logic_error("TODO: berechne");
}

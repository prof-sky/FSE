// Prüfprogramm für den Kern: bekannte Werte der Mandelbrot-/Julia-Menge.
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>

#include "fractalkern.hpp"

int main() {
    // 1. Mandelbrot: der Nullpunkt liegt in der Menge -> max_iter
    KernEingabe innen{};
    innen.formel = FORMEL_MANDELBROT;
    innen.mitte = {0.0, 0.0};
    innen.breite = 0.01;
    innen.pixel_breite = 3;
    innen.pixel_hoehe = 3;
    innen.max_iter = 50;
    auto feld_innen = berechne(innen);
    assert(feld_innen[4] == 50);

    // 2. Mandelbrot: ein weit außen liegender Punkt flieht sofort
    KernEingabe aussen{};
    aussen.formel = FORMEL_MANDELBROT;
    aussen.mitte = {10.0, 10.0};
    aussen.breite = 0.01;
    aussen.pixel_breite = 3;
    aussen.pixel_hoehe = 3;
    aussen.max_iter = 50;
    auto feld_aussen = berechne(aussen);
    assert(feld_aussen[4] == 0 or feld_aussen[4] == 1);

    // 3. Julia mit c = 0: der Punkt 0 liegt in der Menge, der Punkt 2 flieht
    KernEingabe julia{};
    julia.formel = FORMEL_JULIA;
    julia.julia_c = {0.0, 0.0};
    julia.mitte = {0.0, 0.0};
    julia.breite = 4.0;
    julia.pixel_breite = 3;
    julia.pixel_hoehe = 3;
    julia.max_iter = 40;
    auto feld_julia = berechne(julia);
    assert(feld_julia[4] == 40);  // Mitte = 0 -> innen

    // 4. Grad 3 ändert das Bild: c = -1 liegt für Grad 2 in der Menge, für Grad 3 nicht
    //    (3 x 3 Pixel: bei 1 Pixel wäre die Abbildung wegen pixel_breite - 1 = 0 undefiniert)
    KernEingabe g2{};
    g2.mitte = {-1.0, 0.0};
    g2.breite = 0.001;
    g2.pixel_breite = 3;
    g2.pixel_hoehe = 3;
    g2.max_iter = 30;
    auto feld_g2 = berechne(g2);
    KernEingabe g3 = g2;
    g3.grad = 3;
    auto feld_g3 = berechne(g3);
    assert(feld_g2[4] == 30);
    assert(feld_g3[4] < feld_g2[4]);

    // 5. Fehlerfälle
    bool gemeldet = false;
    try {
        KernEingabe kaputt{};
        kaputt.grad = 1;
        berechne(kaputt);
    } catch (const std::invalid_argument&) {
        gemeldet = true;
    }
    assert(gemeldet);

    gemeldet = false;
    try {
        KernEingabe unbekannt{};
        unbekannt.formel = "newton";
        berechne(unbekannt);
    } catch (const std::invalid_argument&) {
        gemeldet = true;
    }
    assert(gemeldet);

    // 6. Form und Größe des Feldes
    KernEingabe bild{};
    bild.pixel_breite = 800;
    bild.pixel_hoehe = 600;
    bild.max_iter = 200;
    auto feld_bild = berechne(bild);
    assert(feld_bild.size() == 800u * 600u);

    std::cout << "Alle Kern-Pruefungen bestanden." << std::endl;
    return 0;
}

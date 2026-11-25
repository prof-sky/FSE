cmake_minimum_required(VERSION 3.20)
project(fractalkern LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Ohne Angabe optimiert bauen (sonst Debug-Geschwindigkeit, Kriterium 1 in Gefahr).
if(NOT CMAKE_BUILD_TYPE AND NOT CMAKE_CONFIGURATION_TYPES)
  set(CMAKE_BUILD_TYPE Release CACHE STRING "Build-Typ" FORCE)
endif()

find_package(Python COMPONENTS Interpreter Development.Module REQUIRED)

# Per pip installiertes nanobind auffinden (laut nanobind-Doku, Abschnitt Building).
execute_process(
  COMMAND "${Python_EXECUTABLE}" -m nanobind --cmake_dir
  OUTPUT_STRIP_TRAILING_WHITESPACE OUTPUT_VARIABLE nanobind_ROOT)
find_package(nanobind CONFIG REQUIRED)

# Bindung und Kern werden gemeinsam als Erweiterungsmodul gebaut.
nanobind_add_module(fractalkern fractalkern.cpp bindung.cpp)

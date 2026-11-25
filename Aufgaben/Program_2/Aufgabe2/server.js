const readline = require("readline");

const rl = readline.createInterface({ input: process.stdin });

rl.on("line", (line) => {
    const x = parseFloat(line);            // Zeile in Zahl umwandeln
    const quadrat = x * x;                 // Quadrat berechnen
    process.stdout.write(quadrat + "\n");  // Ergebnis auf stdout schreiben
});
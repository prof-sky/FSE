import subprocess

proc = subprocess.Popen(
    ["node", "server.js"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    text=True,
)

while True:
    zeile = input()                  # Zahl im Terminal eingeben
    proc.stdin.write(zeile + "\n")   # an den JS-Prozess schicken
    proc.stdin.flush()               # Zeile sofort übertragen
    print(float(proc.stdout.readline().strip()))  # Antwort als Zahl ausgeben
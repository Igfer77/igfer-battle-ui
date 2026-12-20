"""Verifica el JAR publicado sin ejecutar el cliente."""
import argparse
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument("jar", type=Path)
args = parser.parse_args()
entries = [line.split() for line in (root / "SHA256SUMS.txt").read_text().splitlines()]
if sha256(args.jar.read_bytes()).hexdigest() != entries[0][0]:
    raise SystemExit("El JAR no coincide con 0.2.226.")
with ZipFile(args.jar) as jar:
    if jar.testzip():
        raise SystemExit("Archivo dañado.")
    for item in ["Skin.class", "Level.class", "igferTypes.png", "ch.class", "de.class", "Polish.class", "Igfer.class", "igferStar.png", "igferField.png", "novaGender.png", "nova-stats.png"]:
        jar.getinfo("com/monmmo/client/z/b/" + item)
print("0.2.226 verificada. El cliente no se ha ejecutado.")


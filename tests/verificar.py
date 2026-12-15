"""Verifica el instalador local y un JAR generado sin ejecutar el cliente."""
import argparse
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument("jar", type=Path)
args = parser.parse_args()
entries = [line.split() for line in (root / "SHA256SUMS.txt").read_text().splitlines()]
if sha256((root / entries[0][1]).read_bytes()).hexdigest() != entries[0][0]:
    raise SystemExit("El instalador HTML no coincide con el publicado.")
if sha256(args.jar.read_bytes()).hexdigest() not in {h for h, _ in entries[1:]}:
    raise SystemExit("El JAR no corresponde a una salida verificada de RC9.8.8-test.")
with ZipFile(args.jar) as jar:
    if jar.testzip():
        raise SystemExit("Archivo dañado.")
    for item in ["igferTypes.png", "ch.class", "Igfer.class", "igferStar.png", "igferField.png", "novaGender.png", "nova-stats.png"]:
        jar.getinfo("com/monmmo/client/z/b/" + item)
print("RC9.8.8-test verificada. El cliente no se ha ejecutado.")

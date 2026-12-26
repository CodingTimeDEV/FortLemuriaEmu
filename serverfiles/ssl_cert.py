"""Self-signed SSL-Zertifikat erzeugen (benötigt: pip install cryptography)."""

import ipaddress
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path

from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.x509.oid import NameOID


def create_self_signed_cert(
    cert_path: str | Path,
    key_path: str | Path,
    hostname: str = "127.0.0.1",
    days: int = 3650,
) -> None:
    """Erzeugt ein self-signed Zertifikat samt privatem Schlüssel (PEM)."""
    cert_path, key_path = Path(cert_path), Path(key_path)
    cert_path.parent.mkdir(parents=True, exist_ok=True)
    key_path.parent.mkdir(parents=True, exist_ok=True)

    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, hostname)])

    # Clients prüfen den Subject Alternative Name, nicht den Common Name
    try:
        alt_name = x509.IPAddress(ipaddress.ip_address(hostname))
    except ValueError:
        alt_name = x509.DNSName(hostname)

    now = datetime.now(timezone.utc)
    cert = (
        x509.CertificateBuilder()
        .subject_name(name)
        .issuer_name(name)  # self-signed: Aussteller = Inhaber
        .public_key(key.public_key())
        .serial_number(x509.random_serial_number())
        .not_valid_before(now - timedelta(minutes=5))  # Toleranz für Uhrabweichungen
        .not_valid_after(now + timedelta(days=days))
        .add_extension(x509.SubjectAlternativeName([alt_name]), critical=False)
        .sign(key, hashes.SHA256())
    )

    # Schlüssel nur für den Besitzer lesbar anlegen (wirkt unter Linux/macOS)
    fd = os.open(key_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "wb") as f:
        f.write(key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.TraditionalOpenSSL,  # "BEGIN RSA PRIVATE KEY"
            encryption_algorithm=serialization.NoEncryption(),
        ))
    cert_path.write_bytes(cert.public_bytes(serialization.Encoding.PEM))


def ensure_cert(
    cert_path: str | Path,
    key_path: str | Path,
    hostname: str = "127.0.0.1",
    days: int = 3650,
) -> bool:
    """Prüft, ob beide Dateien existieren, und erstellt sie andernfalls.

    Rückgabe: True, wenn neu erzeugt wurde, sonst False.
    Existiert nur eine der beiden, wird abgebrochen statt überschrieben.
    """
    cert_exists = Path(cert_path).is_file()
    key_exists = Path(key_path).is_file()

    if cert_exists and key_exists:
        return False
    if cert_exists or key_exists:
        vorhanden = cert_path if cert_exists else key_path
        raise FileExistsError(
            f"Nur {vorhanden} ist vorhanden. Bitte prüfen und löschen/verschieben."
        )

    create_self_signed_cert(cert_path, key_path, hostname, days)
    return True

from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding

private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
public_key = private_key.public_key()

document = input("Enter document text: ")
doc_bytes = document.encode()

signature = private_key.sign(
    doc_bytes,
    padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
    hashes.SHA256(),
)
print("Signature (hex):", signature.hex()[:80], "...")

try:
    public_key.verify(
        signature,
        doc_bytes,
        padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
        hashes.SHA256(),
    )
    print("Verification: VALID - document is genuine")
except Exception:
    print("Verification: INVALID - document was tampered")
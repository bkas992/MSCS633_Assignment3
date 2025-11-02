# qr_code_generator.py
# Generates a QR code from any URL entered by the user

import qrcode

def generate_qr(url, file_name):
    """Generate and save a QR code for the given URL."""
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4
    )
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(file_name)
    print(f"QR code saved as {file_name}")

def main():
    # Ask user for a URL
    url = input("Enter a URL to generate QR code (e.g., https://www.bioxsystems.com): ").strip()
    output = "generated_qr_code.png"
    generate_qr(url, output)

if __name__ == "__main__":
    main()

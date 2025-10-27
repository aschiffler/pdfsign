from pyhanko.sign import signers
from pyhanko import stamp
from pyhanko.pdf_utils.incremental_writer import IncrementalPdfFileWriter
from pyhanko.sign import timestamps
from pyhanko.pdf_utils import text, layout, images
import os

import sys
import time
import getpass
import logging

import argparse

logger = logging.getLogger(__name__)

def main():
    parser = argparse.ArgumentParser(description="Sign a PDF document.")
    parser.add_argument("pdf_file", help="Path to the PDF file to sign.") 

    args = parser.parse_args()

    pdftosign = args.pdf_file

    # Determine the base directory, handling PyInstaller's temporary folder
    if getattr(sys, 'frozen', False):
        # If the application is run as a bundle, the script is in a temp folder.
        # sys.executable is the path to the executable file.
        script_dir = os.path.dirname(sys.executable)
    else:
        # Running as a normal .py script
        script_dir = os.path.dirname(os.path.abspath(__file__))
    cert_files = [os.path.join(script_dir, f) for f in os.listdir(script_dir) if f.lower().endswith(('.p12', '.pfx'))]

    if not cert_files:
        print(f"Error: No .p12 or .pfx certificate file found in the script's directory: {script_dir}")
        return

    cert_file = cert_files[0]
    if len(cert_files) > 1:
        # Show just the filename in the warning for brevity
        print(f"Warning: Multiple certificate files found. Using the first one: {os.path.basename(cert_file)}")
    
    passphrase = getpass.getpass(f"Enter passphrase for '{cert_file}': ").encode('utf-8')
    signer = signers.SimpleSigner.load_pkcs12(
        pfx_file=cert_file, passphrase=passphrase
    )

    meta = signers.PdfSignatureMetadata(
        field_name='signture', md_algorithm='sha256',
        use_pades_lta=True
    )

    timestamper = timestamps.HTTPTimeStamper(
        url='https://freetsa.org/tsr'
    )

    try:
        with open(pdftosign, 'rb') as doc:
            w = IncrementalPdfFileWriter(doc)

            pdf_signer = signers.PdfSigner(
                meta,
                signer=signer,
                stamp_style=stamp.TextStampStyle(
                    border_width=0,
                    stamp_text='Digitally signed by:\n%(signer)s\nDate: %(ts)s',
                    text_box_style=text.TextBoxStyle(font_size=14, text_color=(0,0,0)),
                    background_opacity=0.4,
                    background=images.PdfImage('signature.png',box=layout.BoxConstraints(200,50)),
                ),
                timestamper=timestamper
                )
            
            base, ext = os.path.splitext(pdftosign)
            output_filename = f"{base}-signed{ext}"
            with open(output_filename, 'wb') as outf:
                pdf_signer.sign_pdf(w, output=outf)
            print(f"Successfully signed '{pdftosign}' and saved as '{output_filename}'")
    except FileNotFoundError:
        print(f"Error: PDF file '{pdftosign}' not found.")
        pass
    except Exception as e:
        print(f"An error occurred during signing: {e}")
        pass
    
    print("Exiting in 7 seconds...")
    time.sleep(7)

if __name__ == '__main__':
    main()
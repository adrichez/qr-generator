#!/usr/bin/env python3

#&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&
# IMPORTACIÓN DE LIBRERÍAS
#&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&

import qrcode
from PIL import Image, ImageDraw
import os






#&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&
# FUNCIONES
#&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&

############################################################################################################
# Función para crear un código QR simple
############################################################################################################

def crear_qr_simple(url, fill_color, back_color, output_path):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill_color=fill_color, back_color=back_color)
    img.save(output_path)
    print(f"\n✅ QR simple generado en: {output_path}\n")




############################################################################################################
# Función para crear un código QR con logo
############################################################################################################

def crear_qr_con_logo(url, fill_color, back_color, logo_path, logo_scale, output_path):
    # Limpiar posibles comillas de la ruta del logo
    logo_path = logo_path.strip().strip("'\"")

    # Crear el QR
    qr = qrcode.QRCode(
        version=2,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)

    qr_img = qr.make_image(fill_color=fill_color, back_color=back_color).convert("RGB")

    # Cargar logo
    try:
        logo = Image.open(logo_path).convert("RGBA")
    except FileNotFoundError:
        print(f"\n❌ No se encontró el archivo: {logo_path}")
        print("🙏 Por favor, verifica la ruta e inténtalo de nuevo.\n")
        return

    qr_width, qr_height = qr_img.size
    logo_size = int(qr_width * logo_scale)
    logo = logo.resize((logo_size, logo_size))

    # Crear máscara circular
    mask = Image.new("L", (logo_size, logo_size), 0)
    draw = ImageDraw.Draw(mask)
    draw.ellipse((0, 0, logo_size, logo_size), fill=255)

    circular_logo = Image.new("RGBA", (logo_size, logo_size))
    circular_logo.paste(logo, (0, 0), mask=mask)

    # Posicionar en el centro
    pos = ((qr_width - logo_size) // 2, (qr_height - logo_size) // 2)
    qr_img.paste(circular_logo, pos, mask=circular_logo)

    qr_img.save(output_path)
    print(f"\n✅ QR con logo generado en: {output_path}\n")




############################################################################################################
# Función principal con interacción de usuario
############################################################################################################

def main():
    os.makedirs("QRs", exist_ok=True)

    print("============================================================================================")
    print("GENERADOR DE CÓDIGOS QR")
    print("============================================================================================\n")
    print("¿Qué tipo de código QR deseas generar?")
    print("---------------------------------------")
    print(" 1) Simple")
    print(" 2) Con logo")
    tipo = input(" -> Selecciona (1/2): ")

    print("\n¿Qué URL deseas codificar?")
    print("---------------------------")
    url = input(" -> Introduce el enlace: ")

    print("\n¿Qué colores deseas usar?")
    print("--------------------------")
    fill_color = input(" -> Color del código (hex, ej: #000000) [por defecto: #000000]: ")
    back_color = input(" -> Color del fondo (hex, ej: #FFFFFF) [por defecto: #FFFFFF]: ")

    # Asignar valores por defecto si el usuario presiona Enter
    if not fill_color.strip():
        fill_color = "#000000"
    if not back_color.strip():
        back_color = "#FFFFFF"

    if tipo == "1":
        crear_qr_simple(url, fill_color, back_color, "QRs/qr_simple.png")

    elif tipo == "2":
        print("\n¿Qué logo deseas insertar?")
        print("---------------------------")
        logo_path = input(" -> Ruta absoluta del logo (ej: /Users/usuario/Logos/logo.png): ")

        print("\n¿Qué tamaño relativo deseas para el logo?")
        print("-------------------------------------------")
        logo_scale_input = input(" -> Tamaño del logo (0.1 = 10% del ancho) [por defecto: 0.23]: ")

        # Asignar valor por defecto si se presiona Enter
        if not logo_scale_input.strip():
            logo_scale = 0.23
        else:
            logo_scale = float(logo_scale_input)

        crear_qr_con_logo(url, fill_color, back_color, logo_path, logo_scale, "QRs/qr_logo.png")

    else:
        print("\n❌ Opción no válida")
        print("🙏 Por favor, ejecuta el script de nuevo y selecciona una opción válida\n")






#&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&
# EJECUCIÓN PRINCIPAL DEL SCRIPT
#&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&

if __name__ == "__main__":
    main()

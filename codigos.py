# códigos QR dinámicos con Python
# Contenido actualizable: Permite cambiar la información sin tener que reimprimir o distribuir otra vez el código QR.
# Análisis de escaneos: Posibilidad de contar cuántas veces se ha escaneado el código.
# Personalización: Se pueden usar diseños y colores personalizados manteniendo la función.
# Mayor seguridad: Opción de desactivar temporalmente o redirigir a otras páginas si es necesario.

# Instlación de librerías
# pip install qrcode[pil]==7.3.1
# pip install --upgrade Pillow

import qrcode

# URL a la que apuntará el código QR dinámico (la dirección de tu servidor o un acortador de URL)
dynamic_url = "https://github.com/Ang3logg"

# Generar código QR
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10,
    border=4,
)
qr.add_data(dynamic_url)
qr.make(fit=True)

# Crear la imagen del código QR
img = qr.make_image(fill='black', back_color='white')

# Guardar la imagen
img.save("codigo_qr_dinamico.png")


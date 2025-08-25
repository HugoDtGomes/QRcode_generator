import qrcode
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.moduledrawers.pil import RoundedModuleDrawer
from qrcode.image.styles.colormasks import RadialGradiantColorMask

qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H)
qr.add_data('Pinga Bixo!!!')

# img_1 = qr.make_image(image_factory=StyledPilImage, module_drawer=RoundedModuleDrawer())
# img_1.save("rounded_qr_code.png")
# img_2 = qr.make_image(image_factory=StyledPilImage, color_mask=RadialGradiantColorMask())
# img_2.save("radial.png")
img_3 = qr.make_image(image_factory=StyledPilImage, embedded_image_path="tabu.jpg",module_drawer=RoundedModuleDrawer())
img_3.save("tabu.png")
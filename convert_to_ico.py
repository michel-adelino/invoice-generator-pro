from PIL import Image
import os

def convert_to_ico(png_path, ico_path):
    # Abrir la imagen PNG
    img = Image.open(png_path)
    
    # Convertir a modo RGBA si no lo está
    if img.mode != 'RGBA':
        img = img.convert('RGBA')
    
    # Crear diferentes tamaños de ícono
    sizes = [(16,16), (32,32), (48,48), (64,64), (128,128), (256,256)]
    img.save(ico_path, format='ICO', sizes=sizes)
    
    print(f"Ícono creado exitosamente en: {ico_path}")

if __name__ == "__main__":
    # Rutas de los archivos
    png_file = "logo_gui.png"
    ico_file = "logo_gui.ico"
    
    if os.path.exists(png_file):
        convert_to_ico(png_file, ico_file)
    else:
        print(f"Error: No se encontró el archivo {png_file}") 
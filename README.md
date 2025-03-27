# MB Mecánica General - Generador de Presupuestos

Aplicación para generar presupuestos de manera rápida y profesional.

## Características

- Interfaz gráfica intuitiva
- Generación de PDFs profesionales
- Validación de datos en tiempo real
- Cálculo automático de totales
- Personalizable con logo y datos de la empresa

## Requisitos

- Windows 10 o superior
- Python 3.8 o superior (solo para desarrollo)

## Instalación

### Usuario Final
1. Descargar el archivo ejecutable `mb_mecanica.exe` de la última versión
2. Ejecutar el archivo
3. No requiere instalación adicional

### Desarrollador
1. Clonar el repositorio:
```bash
git clone https://github.com/tu-usuario/mb-mecanica.git
cd mb-mecanica
```

2. Crear y activar entorno virtual:
```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

3. Instalar dependencias:
```bash
pip install -r requirements.txt
```

4. Ejecutar la aplicación:
```bash
python generate_invoice_gui.py
```

## Generación del Ejecutable

Para generar el ejecutable de Windows:

```bash
pyinstaller --onefile --windowed --icon=logo.ico --add-data "logo.png;." generate_invoice_gui.py
```

El ejecutable se generará en la carpeta `dist`.

## Uso

1. Ingresar los datos del presupuesto
2. Agregar items con sus cantidades y precios
3. Hacer clic en "Generar PDF"
4. El PDF se guardará en la misma carpeta del ejecutable

## Soporte

Para reportar problemas o sugerir mejoras, por favor crear un issue en el repositorio.

## Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles. 
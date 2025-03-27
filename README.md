# MB Mecánica General - Generador de Presupuestos

Aplicación para generar presupuestos de manera rápida y profesional.

## Características

- Interfaz gráfica intuitiva
- Generación de PDFs profesionales
- Validación automática de datos
- Gestión de items y totales
- Diseño personalizado con logo de la empresa

## Requisitos

- Windows 10 o superior
- Python 3.8 o superior (solo para desarrollo)

## Instalación

### Usuario Final
1. Descargar el archivo ejecutable de la última versión en la sección "Releases"
2. Ejecutar el archivo .exe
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
venv\Scripts\activate  # En Windows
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

## Uso

1. Ingresar los datos del presupuesto
2. Agregar items con sus cantidades y precios
3. Hacer clic en "Generar PDF"
4. El PDF se guardará en la misma carpeta con el nombre "presupuesto_YYYYMMDD_HHMMSS.pdf"

## Estructura del Proyecto

```
mb-mecanica/
├── generate_invoice_gui.py    # Código principal
├── logo.png                   # Logo de la empresa
├── requirements.txt           # Dependencias
└── README.md                  # Este archivo
```

## Licencia

Este proyecto es privado y está reservado para uso exclusivo de MB Mecánica General. 
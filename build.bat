@echo off
echo Creando entorno virtual...
python -m venv venv
call venv\Scripts\activate

echo Instalando dependencias...
pip install -r requirements.txt

echo Generando ejecutable...
pyinstaller --onefile --windowed --icon=logo.ico --add-data "logo.png;." generate_invoice_gui.py

echo Limpiando archivos temporales...
rmdir /s /q build
del /f /q generate_invoice_gui.spec

echo Proceso completado.
pause 
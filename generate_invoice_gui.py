from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                            QHBoxLayout, QLabel, QLineEdit, QPushButton, 
                            QTableWidget, QTableWidgetItem, QMessageBox, 
                            QFrame, QGroupBox, QGridLayout, QSizePolicy, 
                            QScrollArea)
from PyQt6.QtGui import QPixmap, QFont, QRegularExpressionValidator, QIcon, QColor
from PyQt6.QtCore import Qt, QRegularExpression
import sys
from datetime import datetime
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, Image, Flowable
import os
from PyQt6.QtWidgets import QStyledItemDelegate
from PyQt6.QtWidgets import QStyle

class DateInput(QLineEdit):
    def __init__(self):
        super().__init__()
        self.setPlaceholderText("DD/MM/AAAA")
        self.setToolTip("Ingrese la fecha en formato DD/MM/AAAA")
        self.textChanged.connect(self.format_date)
        self.setMaxLength(10)
        
    def format_date(self, text):
        numbers = ''.join(filter(str.isdigit, text))
        
        if len(numbers) > 0:
            formatted = ""
            if len(numbers) <= 2:
                formatted = numbers
            elif len(numbers) <= 4:
                formatted = f"{numbers[:2]}/{numbers[2:]}"
            else:
                formatted = f"{numbers[:2]}/{numbers[2:4]}/{numbers[4:8]}"
            
            self.blockSignals(True)
            self.setText(formatted)
            self.blockSignals(False)
            
            if len(numbers) == 8:
                if self.validate_date(formatted):
                    self.setStyleSheet("background-color: #FFFFFF;")
                else:
                    self.setStyleSheet("background-color: #FFE0E0;")
            else:
                self.setStyleSheet("background-color: #FFE0E0;")
        else:
            self.setStyleSheet("background-color: #FFE0E0;")
    
    def validate_date(self, text):
        try:
            if len(text) != 10:  # Formato DD/MM/AAAA
                return False
                
            day = int(text[:2])
            month = int(text[3:5])
            year = int(text[6:])
            
            # Validación básica
            if not (1 <= month <= 12 and 1 <= day <= 31 and 1900 <= year <= 2100):
                return False
            
            # Validación de días según el mes
            days_in_month = {
                1: 31, 2: 29 if year % 4 == 0 else 28,
                3: 31, 4: 30, 5: 31, 6: 30,
                7: 31, 8: 31, 9: 30, 10: 31,
                11: 30, 12: 31
            }
            
            if day > days_in_month[month]:
                return False
                
            return True
        except ValueError:
            return False
    
    def text(self):
        # Devolver el texto solo si es una fecha válida
        current_text = super().text()
        if self.validate_date(current_text):
            return current_text
        return ""

class EmailInput(QLineEdit):
    def __init__(self):
        super().__init__()
        self.setPlaceholderText("ejemplo@dominio.com")
        # Expresión regular para validar email
        email_regex = QRegularExpression(
            r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        )
        self.validator = QRegularExpressionValidator(email_regex)
        self.setValidator(self.validator)
        self.textChanged.connect(self.validate_email)
        self.setToolTip("Ingrese un email válido")
        
    def validate_email(self, text):
        if text:
            state = self.validator.validate(text, 0)[0]
            if state == QRegularExpressionValidator.State.Acceptable:
                self.setStyleSheet("background-color: #FFFFFF;")
            else:
                self.setStyleSheet("background-color: #FFE0E0;")
        else:
            self.setStyleSheet("background-color: #FFE0E0;")

class PhoneInput(QLineEdit):
    def __init__(self):
        super().__init__()
        self.setPlaceholderText("1234567890")
        self.setToolTip("Ingrese un número de teléfono válido (mínimo 10 dígitos)")
        self.textChanged.connect(self.format_phone)
        self.setMaxLength(15)  # Limitar la longitud máxima
        
    def format_phone(self, text):
        # Remover todo excepto dígitos
        numbers = ''.join(filter(str.isdigit, text))
        
        if len(numbers) > 0:
            # Formatear el número según la cantidad de dígitos
            formatted = ""
            if len(numbers) <= 3:
                formatted = numbers
            elif len(numbers) <= 6:
                formatted = f"{numbers[:3]}-{numbers[3:]}"
            elif len(numbers) <= 10:
                formatted = f"{numbers[:3]}-{numbers[3:6]}-{numbers[6:]}"
            else:
                formatted = f"{numbers[:3]}-{numbers[3:6]}-{numbers[6:10]}"
            
            # Actualizar el texto sin triggear el evento textChanged
            self.blockSignals(True)
            self.setText(formatted)
            self.blockSignals(False)
            
            # Validar y cambiar el color de fondo
            if len(numbers) >= 10:
                self.setStyleSheet("background-color: #FFFFFF;")
            else:
                self.setStyleSheet("background-color: #FFE0E0;")
        else:
            self.setStyleSheet("background-color: #FFE0E0;")
    
    def text(self):
        # Sobrescribir el método text() para devolver solo los números
        return ''.join(filter(str.isdigit, super().text()))

class PresupuestoApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("MB Mecánica General - Generador de Presupuestos")
        # Set window icon
        if os.path.exists("img/logo_gui.png"):
            self.setWindowIcon(QIcon("img/logo_gui.png"))
        
        # Configurar la ventana para que sea redimensionable
        self.setMinimumSize(1024, 768)  # Tamaño mínimo aumentado
        self.showMaximized()  # Mostrar maximizada por defecto
        
        # Configurar el estilo base
        self.setStyleSheet("""
            QMainWindow {
                background-color: #000000;
            }
            QWidget {
                background-color: #000000;
            }
            QScrollArea {
                background-color: #000000;
                border: none;
            }
            QScrollArea > QWidget > QWidget {
                background-color: #000000;
            }
            QLabel {
                color: white;
                font-size: 14px;
                min-width: 100px;
            }
            QMessageBox {
                background-color: #FFFFFF;
            }
            QMessageBox QLabel {
                color: #000000;
                font-size: 14px;
            }
            QMessageBox QPushButton {
                background-color: #FF0000;
                color: white;
                min-width: 65px;
                padding: 6px;
                font-size: 14px;
            }
            QGroupBox {
                color: white;
                border: 1px solid #FF0000;
                margin-top: 2ex;
                padding-top: 15px;
                padding: 20px;
                background-color: #000000;
            }
            QGroupBox::title {
                color: #FF0000;
                subcontrol-origin: margin;
                subcontrol-position: top left;
                padding: 0 5px;
                margin-top: 10px;
                font-size: 18px;
                font-weight: bold;
            }
            QPushButton {
                background-color: #FF0000;
                color: white;
                padding: 8px 15px;
                border: none;
                border-radius: 3px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #CC0000;
            }
            QLineEdit {
                padding: 8px;
                border: 1px solid #FF0000;
                border-radius: 3px;
                background-color: #FFFFFF;
                color: #000000;
                font-size: 14px;
                min-width: 200px;
            }
            QTableWidget {
                background-color: #FFFFFF;
                border: 1px solid #FF0000;
                margin-top: 10px;
                margin-bottom: 20px;
                gridline-color: #CCCCCC;
                font-size: 14px;
            }
            QTableWidget::item {
                padding: 6px;
                color: #000000;
                border-bottom: 1px solid #CCCCCC;
            }
            QHeaderView::section {
                background-color: #FF0000;
                color: white;
                padding: 8px;
                border: none;
                font-size: 14px;
                font-weight: bold;
                text-align: center;
            }
            QTableWidget QTableCornerButton::section {
                background-color: #FF0000;
                border: none;
            }
            QScrollBar:vertical {
                border: none;
                background-color: #000000;
                width: 10px;
                margin: 0px;
            }
            QScrollBar::handle:vertical {
                background-color: #FF0000;
                min-height: 20px;
                border-radius: 5px;
            }
            QScrollBar::add-line:vertical {
                border: none;
                background: none;
                height: 0px;
            }
            QScrollBar::sub-line:vertical {
                border: none;
                background: none;
                height: 0px;
            }
            QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
                background: none;
            }
            QScrollBar:horizontal {
                border: none;
                background-color: #000000;
                height: 10px;
                margin: 0px;
            }
            QScrollBar::handle:horizontal {
                background-color: #FF0000;
                min-width: 20px;
                border-radius: 5px;
            }
            QScrollBar::add-line:horizontal {
                border: none;
                background: none;
                width: 0px;
            }
            QScrollBar::sub-line:horizontal {
                border: none;
                background: none;
                width: 0px;
            }
            QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal {
                background: none;
            }
        """)
        
        self.items_list = []
        self.setup_ui()

    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(8)
        main_layout.setContentsMargins(15, 10, 15, 10)
        
        # Logo - Made smaller and more compact
        logo_frame = QFrame()
        logo_layout = QVBoxLayout(logo_frame)
        logo_layout.setContentsMargins(0, 0, 0, 5)
        
        # Cargar y mostrar la imagen del logo
        logo_label = QLabel()
        if os.path.exists("img/logo_gui.png"):
            pixmap = QPixmap("img/logo_gui.png")
            # Redimensionar la imagen para que se ajuste bien
            pixmap = pixmap.scaled(200, 100, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
            logo_label.setPixmap(pixmap)
            logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        else:
            # Si no se encuentra la imagen, mostrar texto
            logo_label.setText("MB Mecánica General")
            logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            logo_label.setStyleSheet("font-size: 24px; color: #FFFFFF; font-weight: bold;")
        
        logo_layout.addWidget(logo_label)
        main_layout.addWidget(logo_frame)

        # Main content container with scroll area
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        
        content_container = QWidget()
        content_layout = QVBoxLayout(content_container)
        content_layout.setSpacing(10)
        content_layout.setContentsMargins(0, 0, 0, 0)
        
        # Datos del presupuesto - More compact grid layout
        presupuesto_group = QGroupBox("Datos del Presupuesto")
        presupuesto_group.setStyleSheet("""
            QGroupBox {
                padding-top: 10px;
                padding: 15px;
            }
        """)
        presupuesto_layout = QGridLayout()
        presupuesto_layout.setSpacing(6)
        presupuesto_layout.setContentsMargins(10, 5, 10, 5)
        
        # Create and add fields in a more compact grid
        fields = [
            ("Título:", self.create_line_edit()),
            ("Cliente:", self.create_line_edit()),
            ("Vehículo:", self.create_line_edit()),
            ("Patente:", self.create_line_edit()),
            ("Kilómetros:", self.create_line_edit())
        ]
        
        for row, (label_text, input_field) in enumerate(fields):
            label = QLabel(label_text)
            label.setMinimumWidth(60)
            label.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
            presupuesto_layout.addWidget(label, row, 0)
            presupuesto_layout.addWidget(input_field, row, 1)
            
            # Store references to input fields
            if label_text == "Título:":
                self.titulo_input = input_field
            elif label_text == "Cliente:":
                self.cliente_input = input_field
            elif label_text == "Vehículo:":
                self.vehiculo_input = input_field
            elif label_text == "Patente:":
                self.patente_input = input_field
            elif label_text == "Kilómetros:":
                self.kilometros_input = input_field
                self.kilometros_input.setValidator(QRegularExpressionValidator(QRegularExpression(r'[0-9]*')))
        
        presupuesto_group.setLayout(presupuesto_layout)
        content_layout.addWidget(presupuesto_group)

        # Items section
        items_group = QGroupBox("Items")
        items_group.setStyleSheet("""
            QGroupBox {
                padding-top: 10px;
                padding: 15px;
            }
        """)
        items_layout = QVBoxLayout()
        items_layout.setSpacing(8)
        items_layout.setContentsMargins(10, 5, 10, 5)
        
        # Input fields and buttons in a more organized layout
        input_container = QWidget()
        input_layout = QHBoxLayout(input_container)
        input_layout.setSpacing(10)
        input_layout.setContentsMargins(0, 0, 0, 0)
        
        # Left side - Input fields in a grid layout
        fields_container = QWidget()
        fields_layout = QGridLayout(fields_container)
        fields_layout.setSpacing(10)
        fields_layout.setContentsMargins(0, 0, 0, 0)
        
        # Labels en la primera fila
        nombre_label = QLabel("Nombre:")
        nombre_label.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        fields_layout.addWidget(nombre_label, 0, 0)
        
        cantidad_label = QLabel("Cantidad:")
        cantidad_label.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        fields_layout.addWidget(cantidad_label, 0, 1)
        
        costo_label = QLabel("Costo Unit.:")
        costo_label.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        fields_layout.addWidget(costo_label, 0, 2)
        
        # Campos de entrada en la segunda fila
        self.item_nombre = QLineEdit()
        self.item_nombre.setMinimumHeight(30)
        self.item_nombre.setMinimumWidth(300)
        fields_layout.addWidget(self.item_nombre, 1, 0)
        
        self.item_cantidad = QLineEdit()
        self.item_cantidad.setMinimumHeight(30)
        self.item_cantidad.setMinimumWidth(100)
        self.item_cantidad.setValidator(QRegularExpressionValidator(QRegularExpression(r'[1-9][0-9]*')))
        fields_layout.addWidget(self.item_cantidad, 1, 1)
        
        self.item_costo = QLineEdit()
        self.item_costo.setMinimumHeight(30)
        self.item_costo.setMinimumWidth(150)
        self.item_costo.setValidator(QRegularExpressionValidator(QRegularExpression(r'[0-9]*\.?[0-9]+')))
        fields_layout.addWidget(self.item_costo, 1, 2)
        
        # Configurar el estiramiento de las columnas
        fields_layout.setColumnStretch(0, 2)  # Nombre ocupa más espacio
        fields_layout.setColumnStretch(1, 1)  # Cantidad
        fields_layout.setColumnStretch(2, 1)  # Costo
        
        input_layout.addWidget(fields_container, stretch=1)
        
        # Right side - Buttons in vertical layout
        buttons_container = QWidget()
        buttons_layout = QVBoxLayout(buttons_container)
        buttons_layout.setSpacing(5)
        buttons_layout.setContentsMargins(0, 0, 0, 0)
        buttons_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        
        add_button = QPushButton("Agregar")
        add_button.setFixedSize(100, 30)
        add_button.clicked.connect(self.add_item)
        add_button.setStyleSheet("""
            QPushButton {
                background-color: #28A745;
                color: white;
                border-radius: 3px;
                font-size: 12px;
                font-weight: bold;
            }
            QPushButton:hover { background-color: #218838; }
        """)
        
        delete_button = QPushButton("Eliminar")
        delete_button.setFixedSize(100, 30)
        delete_button.clicked.connect(self.delete_item)
        delete_button.setStyleSheet("""
            QPushButton {
                background-color: #DC3545;
                color: white;
                border-radius: 3px;
                font-size: 12px;
                font-weight: bold;
            }
            QPushButton:hover { background-color: #C82333; }
        """)
        
        new_button = QPushButton("Nuevo")
        new_button.setFixedSize(100, 30)
        new_button.clicked.connect(self.clear_all_data)
        new_button.setStyleSheet("""
            QPushButton {
                background-color: #007BFF;
                color: white;
                border-radius: 3px;
                font-size: 12px;
                font-weight: bold;
            }
            QPushButton:hover { background-color: #0056B3; }
        """)
        
        buttons_layout.addWidget(add_button)
        buttons_layout.addWidget(delete_button)
        buttons_layout.addWidget(new_button)
        buttons_layout.addStretch()
        
        input_layout.addWidget(buttons_container)
        items_layout.addWidget(input_container)
        
        # Table with adjusted sizes and styling
        self.items_table = QTableWidget()
        self.items_table.setMinimumHeight(400)  # Altura mínima para la tabla
        self.items_table.setColumnCount(5)
        self.items_table.setHorizontalHeaderLabels(["Nombre", "Cantidad", "Costo Unit.", "Total", "Total General"])
        
        # Configurar las columnas
        header = self.items_table.horizontalHeader()
        header.setSectionResizeMode(0, header.ResizeMode.Stretch)  # Nombre se estira
        header.setSectionResizeMode(1, header.ResizeMode.Fixed)    # Cantidad fijo
        header.setSectionResizeMode(2, header.ResizeMode.Fixed)    # Costo Unit. fijo
        header.setSectionResizeMode(3, header.ResizeMode.Fixed)    # Total fijo
        header.setSectionResizeMode(4, header.ResizeMode.Fixed)    # Total General fijo
        
        # Establecer anchos específicos para las columnas
        self.items_table.setColumnWidth(1, 100)  # Cantidad
        self.items_table.setColumnWidth(2, 120)  # Costo Unit.
        self.items_table.setColumnWidth(3, 120)  # Total
        self.items_table.setColumnWidth(4, 120)  # Total General
        
        # Ajustar altura de las filas
        self.items_table.verticalHeader().setDefaultSectionSize(25)
        self.items_table.verticalHeader().setVisible(False)
        
        # Configurar el delegate para edición
        delegate = TableItemDelegate(self.items_table)
        self.items_table.setItemDelegate(delegate)
        
        # Conectar el evento de cambio de celda
        self.items_table.cellChanged.connect(self.on_cell_changed)
        
        items_layout.addWidget(self.items_table)
        items_group.setLayout(items_layout)
        content_layout.addWidget(items_group)
        
        # Agregar el contenido al scroll area
        scroll_area.setWidget(content_container)
        main_layout.addWidget(scroll_area)
        
        # Generate PDF button at the bottom
        generate_button = QPushButton("Generar PDF")
        generate_button.setMinimumHeight(30)
        generate_button.clicked.connect(self.generate_pdf)
        main_layout.addWidget(generate_button)

    def create_line_edit(self):
        line_edit = QLineEdit()
        line_edit.setMinimumHeight(25)  # Altura mínima aumentada
        line_edit.setMinimumWidth(500)  # Ancho mínimo mantenido
        line_edit.setStyleSheet("""
            QLineEdit {
                padding: 2px 8px;
                border: 1px solid #FF0000;
                border-radius: 3px;
                background-color: #FFFFFF;
                color: #000000;
                font-size: 14px;  /* Tamaño de fuente aumentado */
            }
        """)
        return line_edit

    def show_error_message(self, title, message, details=None):
        error_msg = QMessageBox()
        error_msg.setIcon(QMessageBox.Icon.Critical)
        error_msg.setWindowTitle(title)
        error_msg.setText(message)
        if details:
            error_msg.setInformativeText(details)
        error_msg.setStyleSheet("""
            QMessageBox {
                background-color: white;
            }
            QMessageBox QLabel {
                color: black;
                font-size: 12px;
                min-height: 40px;
            }
            QMessageBox QPushButton {
                background-color: #FF0000;
                color: white;
                min-width: 80px;
                padding: 6px;
                border-radius: 4px;
            }
            QMessageBox QPushButton:hover {
                background-color: #CC0000;
            }
        """)
        error_msg.exec()

    def show_warning_message(self, title, message):
        warning_msg = QMessageBox()
        warning_msg.setIcon(QMessageBox.Icon.Warning)
        warning_msg.setWindowTitle(title)
        warning_msg.setText(message)
        warning_msg.setStyleSheet("""
            QMessageBox {
                background-color: white;
            }
            QMessageBox QLabel {
                color: black;
                font-size: 12px;
                min-height: 40px;
            }
            QMessageBox QPushButton {
                background-color: #FF0000;
                color: white;
                min-width: 80px;
                padding: 6px;
                border-radius: 4px;
            }
            QMessageBox QPushButton:hover {
                background-color: #CC0000;
            }
        """)
        warning_msg.exec()

    def show_success_message(self, title, message, details=None):
        success_msg = QMessageBox()
        success_msg.setIcon(QMessageBox.Icon.Information)
        success_msg.setWindowTitle(title)
        success_msg.setText(message)
        if details:
            success_msg.setInformativeText(details)
        success_msg.setStyleSheet("""
            QMessageBox {
                background-color: white;
            }
            QMessageBox QLabel {
                color: black;
                font-size: 12px;
                min-height: 40px;
            }
            QMessageBox QPushButton {
                background-color: #28A745;
                color: white;
                min-width: 80px;
                padding: 6px;
                border-radius: 4px;
            }
            QMessageBox QPushButton:hover {
                background-color: #218838;
            }
        """)
        success_msg.exec()

    def delete_item(self):
        current_row = self.items_table.currentRow()
        if current_row >= 0:
            msg_box = QMessageBox()
            msg_box.setIcon(QMessageBox.Icon.Question)
            msg_box.setWindowTitle("Confirmar")
            msg_box.setText("¿Está seguro que desea eliminar este item?")
            msg_box.setStandardButtons(QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            msg_box.setDefaultButton(QMessageBox.StandardButton.No)
            msg_box.setStyleSheet("""
                QMessageBox {
                    background-color: white;
                }
                QMessageBox QLabel {
                    color: black;
                    font-size: 12px;
                }
                QMessageBox QPushButton {
                    background-color: #FF0000;
                    color: white;
                    min-width: 80px;
                    padding: 6px;
                }
                QMessageBox QPushButton:hover {
                    background-color: #CC0000;
                }
            """)
            
            reply = msg_box.exec()
            
            if reply == QMessageBox.StandardButton.Yes:
                self.items_table.removeRow(current_row)
                self.items_list.pop(current_row)
                
                # Actualizar el total general solo en la primera fila
                total_general = sum(item['total'] for item in self.items_list)
                # Limpiar la columna del total general
                for i in range(self.items_table.rowCount()):
                    self.items_table.setItem(i, 4, QTableWidgetItem(""))
                # Mostrar el total general solo en la primera fila si hay items
                if self.items_table.rowCount() > 0:
                    total_general_item = QTableWidgetItem(f"${total_general:,.2f}")
                    total_general_item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                    total_general_item.setFlags(total_general_item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                    self.items_table.setItem(0, 4, total_general_item)
                
                self.show_success_message("Éxito", "Item eliminado correctamente")
        else:
            self.show_warning_message(
                "Selección Requerida",
                "Por favor seleccione un item para eliminar"
            )

    def capitalize_words(self, text):
        """Convierte la primera letra de cada palabra a mayúscula."""
        return ' '.join(word.capitalize() for word in text.split())

    def capitalize_first_letter(self, text):
        """Convierte la primera letra del texto a mayúscula."""
        if not text:
            return text
        return text[0].upper() + text[1:].lower()

    def add_item(self):
        # Validar que todos los campos estén completos
        nombre = self.capitalize_words(self.item_nombre.text().strip())
        cantidad_text = self.item_cantidad.text().strip()
        costo_text = self.item_costo.text().strip().replace('$', '').replace(',', '')
        
        # Validar nombre
        if not nombre:
            self.show_warning_message(
                "Campo Requerido",
                "Por favor ingrese el nombre del item"
            )
            self.item_nombre.setFocus()
            return
        
        # Validar cantidad
        try:
            cantidad = int(cantidad_text)
            if cantidad <= 0:
                raise ValueError("La cantidad debe ser mayor a 0")
        except (ValueError, TypeError):
            self.show_warning_message(
                "Cantidad Inválida",
                "Por favor ingrese una cantidad válida (número entero mayor a 0)"
            )
            self.item_cantidad.setFocus()
            return
        
        # Validar costo
        try:
            costo = float(costo_text)
            if costo <= 0:
                raise ValueError("El costo debe ser mayor a 0")
        except (ValueError, TypeError):
            self.show_warning_message(
                "Costo Inválido",
                "Por favor ingrese un costo válido (número mayor a 0)"
            )
            self.item_costo.setFocus()
            return
        
        # Calcular el total
        total = cantidad * costo
        
        # Crear el nuevo item
        new_item = {
            'nombre': nombre,
            'cantidad': cantidad,
            'costo': costo,
            'total': total
        }
        
        # Agregar a la lista de items
        self.items_list.append(new_item)
        
        # Actualizar la tabla
        row = self.items_table.rowCount()
        self.items_table.insertRow(row)
        
        # Agregar los datos a la tabla
        nombre_item = QTableWidgetItem(nombre)
        cantidad_item = QTableWidgetItem(str(cantidad))
        costo_item = QTableWidgetItem(f"${costo:,.2f}")
        total_item = QTableWidgetItem(f"${total:,.2f}")
        
        # Alinear los números a la derecha
        cantidad_item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        costo_item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        total_item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        
        # Solo el total no es editable
        total_item.setFlags(total_item.flags() & ~Qt.ItemFlag.ItemIsEditable)
        
        # Establecer los items en la tabla
        self.items_table.setItem(row, 0, nombre_item)
        self.items_table.setItem(row, 1, cantidad_item)
        self.items_table.setItem(row, 2, costo_item)
        self.items_table.setItem(row, 3, total_item)
        
        # Calcular el total general solo en la primera fila
        total_general = sum(item['total'] for item in self.items_list)
        # Limpiar la columna del total general
        for i in range(self.items_table.rowCount()):
            self.items_table.setItem(i, 4, QTableWidgetItem(""))
        # Mostrar el total general solo en la primera fila
        total_general_item = QTableWidgetItem(f"${total_general:,.2f}")
        total_general_item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        total_general_item.setFlags(total_general_item.flags() & ~Qt.ItemFlag.ItemIsEditable)
        self.items_table.setItem(0, 4, total_general_item)
        
        # Mostrar mensaje de éxito
        self.show_success_message("Éxito", "Item agregado correctamente")
        
        # Limpiar los campos de entrada
        self.item_nombre.clear()
        self.item_cantidad.clear()
        self.item_costo.clear()
        
        # Poner el foco en el campo de nombre
        self.item_nombre.setFocus()

    def generate_pdf(self):
        # Validar campos obligatorios antes de generar PDF
        if not self.validate_required_fields():
            return
            
        data = {
            'empresa': "MB Mecánica General",
            'titulo': self.capitalize_first_letter(self.titulo_input.text().strip()),
            'cliente': self.capitalize_first_letter(self.cliente_input.text().strip()),
            'vehiculo': self.capitalize_first_letter(self.vehiculo_input.text().strip()),
            'patente': self.patente_input.text().strip().upper(),
            'kilometros': self.kilometros_input.text().strip(),
            'items': [{
                'nombre': self.capitalize_first_letter(item['nombre']),
                'cantidad': item['cantidad'],
                'costo': item['costo'],
                'total': item['total']
            } for item in self.items_list]
        }
        
        try:
            filename = self.generate_pdf_file(data)
            self.show_success_message(
                "Presupuesto Generado",
                "El PDF se ha generado correctamente",
                f"Archivo guardado como:\n{filename}"
            )
        except Exception as e:
            self.show_error_message(
                "Error",
                "Error al generar el PDF",
                str(e)
            )

    def validate_required_fields(self):
        # Validar título
        if not self.titulo_input.text().strip():
            self.show_warning_message(
                "Campo Requerido",
                "Por favor ingrese el título del presupuesto"
            )
            self.titulo_input.setFocus()
            return False

        # Validar cliente
        if not self.cliente_input.text().strip():
            self.show_warning_message(
                "Campo Requerido",
                "Por favor ingrese el nombre del cliente"
            )
            self.cliente_input.setFocus()
            return False

        # Validar vehículo
        if not self.vehiculo_input.text().strip():
            self.show_warning_message(
                "Campo Requerido",
                "Por favor ingrese el vehículo"
            )
            self.vehiculo_input.setFocus()
            return False

        # Validar que haya al menos un item
        if len(self.items_list) == 0:
            self.show_warning_message(
                "Items Requeridos",
                "Por favor agregue al menos un item al presupuesto"
            )
            self.item_nombre.setFocus()
            return False
            
        return True

    def generate_pdf_file(self, data):
        # Asegurarse de que el directorio Presupuestos exista
        presupuestos_dir = "Presupuestos"
        try:
            if not os.path.exists(presupuestos_dir):
                os.makedirs(presupuestos_dir, exist_ok=True)
        except Exception as e:
            # Si no se puede crear en la ruta actual, intentar en el directorio del usuario
            user_home = os.path.expanduser("~")
            presupuestos_dir = os.path.join(user_home, "Presupuestos")
            try:
                os.makedirs(presupuestos_dir, exist_ok=True)
            except Exception as e:
                self.show_error_message(
                    "Error",
                    "No se pudo crear el directorio de Presupuestos",
                    f"Por favor, cree manualmente la carpeta 'Presupuestos' o ejecute el programa como administrador.\nDetalles: {str(e)}"
                )
                return None

        # Generar nombre de archivo único
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = os.path.join(presupuestos_dir, f"Presupuesto_{data['cliente']}_{timestamp}.pdf")
        
        try:
            # Crear el documento PDF
            doc = SimpleDocTemplate(
                filename,
                pagesize=letter,
                rightMargin=inch/2,
                leftMargin=inch/2,
                topMargin=inch/2,
                bottomMargin=inch/2
            )
            
            styles = getSampleStyleSheet()
            elements = []
            
            # Crear tabla de encabezado con logo y datos de la empresa
            try:
                logo = Image('img/logo.png', width=2*inch, height=1*inch)
                company_info = [
                    [Paragraph("<para fontSize=14><b>MB MECÁNICA GENERAL</b></para>", styles['Normal'])],
                    [Paragraph("<para fontSize=11>Matias Battagion</para>", styles['Normal'])],
                    [Paragraph("<para fontSize=11>Almirante Brown 838, Tupungato, Mendoza</para>", styles['Normal'])],
                    [Paragraph("<para fontSize=11>+5492622408844</para>", styles['Normal'])]
                ]
                header_table = Table([[logo, Table(company_info, colWidths=[300])]], 
                                   colWidths=[144, 380])
            except:
                company_info = [
                    [Paragraph("<para fontSize=18><b>MB MECÁNICA GENERAL</b></para>", styles['Normal'])],
                    [Paragraph("<para fontSize=11>Matias Battagion</para>", styles['Normal'])],
                    [Paragraph("<para fontSize=11>Almirante Brown 838, Tupungato, Mendoza</para>", styles['Normal'])],
                    [Paragraph("<para fontSize=11>+5492622408844</para>", styles['Normal'])]
                ]
                header_table = Table([Table(company_info, colWidths=[500])], 
                                   colWidths=[500])

            header_table.setStyle(TableStyle([
                ('ALIGN', (0, 0), (0, 0), 'LEFT'),
                ('ALIGN', (1, 0), (1, 0), 'LEFT'),
                ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                ('LEFTPADDING', (1, 0), (1, 0), 30),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
                ('TOPPADDING', (0, 0), (-1, -1), 3),
            ]))
            
            elements.append(header_table)
            elements.append(Spacer(1, 20))

            # Línea separadora
            elements.append(Paragraph("<hr width='100%'/>", styles['Normal']))
            elements.append(Spacer(1, 15))

            # Información del presupuesto en formato de lista
            info_style = ParagraphStyle(
                'InfoStyle',
                parent=styles['Normal'],
                fontSize=11,
                leading=14,
                spaceAfter=8
            )

            # Crear un estilo para las etiquetas
            label_style = """
                <b><font color="#666666">%s:</font></b>
            """

            # Crear un estilo para los valores
            value_style = """
                <font color="#000000">%s</font>
            """

            # Crear dos columnas de información
            left_column = [
                [Paragraph(f"{label_style % 'FECHA'} {value_style % datetime.now().strftime('%d/%m/%Y')}", info_style)],
                [Paragraph(f"{label_style % 'TÍTULO'} {value_style % data['titulo']}", info_style)],
                [Paragraph(f"{label_style % 'CLIENTE'} {value_style % data['cliente']}", info_style)]
            ]

            right_column = [
                [Paragraph(f"{label_style % 'VEHÍCULO'} {value_style % data['vehiculo']}", info_style)],
                [Paragraph(f"{label_style % 'PATENTE'} {value_style % data['patente']}", info_style)],
                [Paragraph(f"{label_style % 'KILÓMETROS'} {value_style % data['kilometros']}", info_style)]
            ]

            # Crear tabla con dos columnas
            info_table = Table([[Table(left_column, colWidths=[250]), Table(right_column, colWidths=[250])]], 
                             colWidths=[250, 250], spaceBefore=5)
            info_table.setStyle(TableStyle([
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                ('LEFTPADDING', (0, 0), (-1, -1), 0),
                ('RIGHTPADDING', (0, 0), (-1, -1), 0),
                ('TOPPADDING', (0, 0), (-1, -1), 2),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 2),
            ]))

            elements.append(info_table)
            elements.append(Spacer(1, 15))

            # Línea separadora antes de los items
            elements.append(Paragraph("<hr width='100%' color='#CCCCCC'/>", styles['Normal']))
            elements.append(Spacer(1, 10))

            # Título de items
            elements.append(Paragraph("<para fontSize=12><b>DETALLE DE ITEMS</b></para>", styles['Normal']))
            elements.append(Spacer(1, 8))

            # Tabla de items
            if data['items']:
                items_data = [['Descripción', 'Cantidad', 'Precio Unit.', 'Total']]  # Encabezados
                
                # Agregar items
                for item in data['items']:
                    items_data.append([
                        item['nombre'],
                        f"{item['cantidad']}",
                        f"${item['costo']:,.2f}",
                        f"${item['total']:,.2f}"
                    ])
                
                # Calcular el total general
                total_general = sum(item['total'] for item in data['items'])
                
                # Crear tabla de items
                items_table = Table(items_data, colWidths=[250, 75, 100, 100])
                items_table.setStyle(TableStyle([
                    ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
                    ('FONTSIZE', (0, 0), (-1, -1), 10),
                    ('BACKGROUND', (0, 0), (-1, 0), colors.black),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
                    ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, 0), 10),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 6),
                    ('TOPPADDING', (0, 0), (-1, 0), 6),
                    ('TEXTCOLOR', (0, 1), (-1, -1), colors.black),
                    ('ALIGN', (1, 1), (-1, -1), 'RIGHT'),
                    ('GRID', (0, 0), (-1, -1), 0.5, colors.black),
                    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.whitesmoke]),
                ]))
                
                elements.append(items_table)
                
                # Tabla de total
                elements.append(Spacer(1, 8))
                total_table = Table([['', '', 'Total General:', f"${total_general:,.2f}"]], 
                                  colWidths=[250, 75, 100, 100])
                total_table.setStyle(TableStyle([
                    ('FONTNAME', (-2, -1), (-1, -1), 'Helvetica-Bold'),
                    ('FONTSIZE', (-2, -1), (-1, -1), 12),
                    ('ALIGN', (-2, -1), (-1, -1), 'RIGHT'),
                    ('LINEABOVE', (-2, -1), (-1, -1), 1, colors.black),
                ]))
                
                elements.append(total_table)
            
            # Términos y condiciones
            elements.append(Spacer(1, 20))
            elements.append(Paragraph("<para fontSize=12><b>TÉRMINOS Y CONDICIONES</b></para>", styles['Normal']))
            elements.append(Spacer(1, 8))
            
            # Lista de términos y condiciones
            terms = [
                "1. Este presupuesto tiene una validez de 10 días a partir de la fecha de emisión.",
                "2. La forma de pago deberá ser acordada antes de comenzar el trabajo."
            ]
            
            for term in terms:
                elements.append(Paragraph(f"<para fontSize=9>{term}</para>", styles['Normal']))
                elements.append(Spacer(1, 4))

            # Crear una clase para el pie de página fijo
            class FooterCanvas:
                def __init__(self, pdf_doc):
                    self.pdf_doc = pdf_doc
                    self.width = pdf_doc.pagesize[0] - pdf_doc.leftMargin - pdf_doc.rightMargin
                    self.height = pdf_doc.pagesize[1]

                def onPage(self, canvas, doc):
                    canvas.saveState()
                    # Configurar el mensaje de agradecimiento
                    canvas.setFont('Helvetica', 10)
                    message = "Gracias por confiar en MB Mecánica General"
                    # Calcular el ancho del texto para centrarlo
                    text_width = canvas.stringWidth(message, 'Helvetica', 10)
                    # Centrar el texto considerando los márgenes
                    x = doc.leftMargin + (self.width - text_width) / 2
                    # Colocar el mensaje cerca del borde inferior
                    canvas.drawString(x, 50, message)
                    canvas.restoreState()

            # Generar PDF con el pie de página personalizado
            doc.build(elements, onFirstPage=FooterCanvas(doc).onPage, onLaterPages=FooterCanvas(doc).onPage)
            return filename
        except Exception as e:
            self.show_error_message(
                "Error",
                "Error al generar el PDF",
                str(e)
            )
            return None

    def clear_all_data(self):
        msg_box = QMessageBox()
        msg_box.setIcon(QMessageBox.Icon.Question)
        msg_box.setWindowTitle("Confirmar")
        msg_box.setText("¿Está seguro que desea borrar todos los datos?")
        msg_box.setInformativeText("Esta acción comenzará un nuevo presupuesto.")
        msg_box.setStandardButtons(QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        msg_box.setDefaultButton(QMessageBox.StandardButton.No)
        msg_box.setStyleSheet("""
            QMessageBox {
                background-color: white;
                min-width: 400px;
            }
            QMessageBox QLabel {
                color: black;
                font-size: 12px;
                min-height: 40px;
                padding: 10px;
            }
            QMessageBox QPushButton {
                background-color: #FF0000;
                color: white;
                min-width: 100px;
                padding: 8px;
                border-radius: 4px;
                margin: 5px;
            }
            QMessageBox QPushButton:hover {
                background-color: #CC0000;
            }
        """)
        
        reply = msg_box.exec()
        
        if reply == QMessageBox.StandardButton.Yes:
            # Clear all input fields in the form
            self.titulo_input.clear()
            self.cliente_input.clear()
            self.vehiculo_input.clear()
            self.patente_input.clear()
            self.kilometros_input.clear()
            
            # Clear item input fields
            self.item_nombre.clear()
            self.item_cantidad.clear()
            self.item_costo.clear()
            
            # Clear items table
            self.items_table.setRowCount(0)
            self.items_list.clear()
            
            # Focus en el primer campo
            self.titulo_input.setFocus()
            
            self.show_success_message("Éxito", "Todos los datos han sido borrados.")

    def on_cell_changed(self, row, column):
        # Evitar recursión infinita
        self.items_table.cellChanged.disconnect(self.on_cell_changed)
        
        try:
            if column == 0:  # Nombre
                nombre = self.items_table.item(row, 0).text().strip()
                if nombre:
                    self.items_list[row]['nombre'] = nombre
                else:
                    self.items_table.item(row, 0).setText(self.items_list[row]['nombre'])
            elif column in [1, 2]:  # Cantidad o Costo
                # Obtener el item de la tabla
                cantidad_item = self.items_table.item(row, 1)
                costo_item = self.items_table.item(row, 2)
                
                if cantidad_item is None or costo_item is None:
                    return
                
                # Obtener y validar cantidad
                try:
                    cantidad = int(cantidad_item.text())
                    if cantidad <= 0:
                        raise ValueError("La cantidad debe ser mayor a 0")
                except ValueError:
                    self.show_warning_message(
                        "Cantidad Inválida",
                        "La cantidad debe ser un número entero positivo"
                    )
                    cantidad_item.setText(str(self.items_list[row]['cantidad']))
                    return
                
                # Obtener y validar precio
                try:
                    costo_text = costo_item.text().replace('$', '').replace(',', '')
                    costo = float(costo_text)
                    if costo <= 0:
                        raise ValueError("El costo debe ser mayor a 0")
                except ValueError:
                    self.show_warning_message(
                        "Costo Inválido",
                        "El costo debe ser un número válido mayor a 0"
                    )
                    costo_item.setText(f"${self.items_list[row]['costo']:,.2f}")
                    return
                
                # Calcular el total
                total = cantidad * costo
                
                # Actualizar el total en la tabla
                total_item = QTableWidgetItem(f"${total:,.2f}")
                total_item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                total_item.setFlags(total_item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                self.items_table.setItem(row, 3, total_item)
                
                # Actualizar el item en la lista
                self.items_list[row]['cantidad'] = cantidad
                self.items_list[row]['costo'] = costo
                self.items_list[row]['total'] = total
                
                # Formatear el costo con el formato de moneda
                costo_item.setText(f"${costo:,.2f}")
                costo_item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                
                # Alinear la cantidad a la derecha
                cantidad_item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                
                # Actualizar el total general solo en la primera fila
                total_general = sum(item['total'] for item in self.items_list)
                # Limpiar la columna del total general
                for i in range(self.items_table.rowCount()):
                    self.items_table.setItem(i, 4, QTableWidgetItem(""))
                # Mostrar el total general solo en la primera fila
                total_general_item = QTableWidgetItem(f"${total_general:,.2f}")
                total_general_item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                total_general_item.setFlags(total_general_item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                self.items_table.setItem(0, 4, total_general_item)
                
        except Exception as e:
            self.show_error_message(
                "Error",
                "Error al actualizar el item",
                f"Detalles: {str(e)}"
            )
            # Si hay cualquier error, revertir los cambios
            if column == 1:  # Si el error fue en cantidad
                self.items_table.item(row, 1).setText(str(self.items_list[row]['cantidad']))
            elif column == 2:  # Si el error fue en precio
                self.items_table.item(row, 2).setText(f"${self.items_list[row]['costo']:,.2f}")
            
        finally:
            # Reconectar el evento
            self.items_table.cellChanged.connect(self.on_cell_changed)

class TableItemDelegate(QStyledItemDelegate):
    def __init__(self, parent=None):
        super().__init__(parent)
    
    def createEditor(self, parent, option, index):
        editor = QLineEdit(parent)
        if index.column() == 1:  # Cantidad
            editor.setValidator(QRegularExpressionValidator(QRegularExpression(r'[1-9][0-9]*')))
            editor.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
            editor.setMaximumWidth(60)  # Ancho fijo para cantidad
        elif index.column() == 2:  # Costo
            editor.setValidator(QRegularExpressionValidator(QRegularExpression(r'[0-9]*\.?[0-9]+')))
            editor.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
            editor.setMaximumWidth(80)  # Ancho fijo para costo
        
        editor.setStyleSheet("""
            QLineEdit {
                border: 1px solid #FF0000;
                background: white;
                padding: 1px;
            }
        """)
        return editor
    
    def updateEditorGeometry(self, editor, option, index):
        rect = option.rect
        if index.column() == 1:  # Cantidad
            width = min(60, rect.width())
            x = rect.x() + (rect.width() - width) // 2
        elif index.column() == 2:  # Costo
            width = min(80, rect.width())
            x = rect.x() + (rect.width() - width) // 2
        else:  # Nombre
            width = rect.width()
            x = rect.x()
        
        height = min(rect.height(), 25)  # Altura máxima de 25px
        y = rect.y() + (rect.height() - height) // 2
        
        editor.setGeometry(x, y, width, height)
    
    def setEditorData(self, editor, index):
        value = index.model().data(index, Qt.ItemDataRole.EditRole)
        if index.column() == 2:  # Costo
            value = value.replace('$', '').replace(',', '')
        editor.setText(str(value))
        editor.selectAll()
    
    def setModelData(self, editor, model, index):
        value = editor.text().strip()
        
        # Encontrar la ventana principal
        main_window = None
        parent = self.parent()
        while parent is not None:
            if isinstance(parent, PresupuestoApp):
                main_window = parent
                break
            parent = parent.parent()
        
        if main_window is not None:
            row = index.row()
            if index.column() == 0:  # Nombre
                if value:
                    main_window.items_list[row]['nombre'] = value
                    model.setData(index, value, Qt.ItemDataRole.EditRole)
                else:
                    model.setData(index, main_window.items_list[row]['nombre'], Qt.ItemDataRole.EditRole)
            elif index.column() == 1:  # Cantidad
                try:
                    cantidad = int(value)
                    if cantidad > 0:
                        main_window.items_list[row]['cantidad'] = cantidad
                        model.setData(index, str(cantidad), Qt.ItemDataRole.EditRole)
                    else:
                        model.setData(index, str(main_window.items_list[row]['cantidad']), Qt.ItemDataRole.EditRole)
                except ValueError:
                    model.setData(index, str(main_window.items_list[row]['cantidad']), Qt.ItemDataRole.EditRole)
            elif index.column() == 2:  # Costo
                try:
                    costo = float(value)
                    if costo > 0:
                        main_window.items_list[row]['costo'] = costo
                        model.setData(index, f"${costo:,.2f}", Qt.ItemDataRole.EditRole)
                    else:
                        model.setData(index, f"${main_window.items_list[row]['costo']:,.2f}", Qt.ItemDataRole.EditRole)
                except ValueError:
                    model.setData(index, f"${main_window.items_list[row]['costo']:,.2f}", Qt.ItemDataRole.EditRole)
    
    def displayText(self, value, locale):
        return str(value)

def main():
    app = QApplication(sys.argv)
    
    # Configurar el manejador global de excepciones
    def exception_hook(exctype, value, traceback):
        error_msg = QMessageBox()
        error_msg.setIcon(QMessageBox.Icon.Critical)
        error_msg.setWindowTitle("Error Inesperado")
        error_msg.setText("Ha ocurrido un error inesperado en la aplicación")
        error_msg.setInformativeText(str(value))
        error_msg.setStyleSheet("""
            QMessageBox {
                background-color: white;
            }
            QMessageBox QLabel {
                color: black;
                font-size: 12px;
                min-height: 40px;
            }
            QMessageBox QPushButton {
                background-color: #FF0000;
                color: white;
                min-width: 80px;
                padding: 6px;
                border-radius: 4px;
            }
            QMessageBox QPushButton:hover {
                background-color: #CC0000;
            }
        """)
        error_msg.exec()
        # Imprimir el error en la consola para debugging
        sys.__excepthook__(exctype, value, traceback)
    
    sys.excepthook = exception_hook
    
    window = PresupuestoApp()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                            QHBoxLayout, QLabel, QLineEdit, QPushButton, 
                            QTableWidget, QTableWidgetItem, QMessageBox, 
                            QFrame, QGroupBox, QGridLayout, QSizePolicy)
from PyQt6.QtGui import QPixmap, QFont, QRegularExpressionValidator, QIcon
from PyQt6.QtCore import Qt, QRegularExpression
import sys
from datetime import datetime
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, Image, Flowable
import os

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
        if os.path.exists("img/logo_gui.ico"):
            self.setWindowIcon(QIcon("img/logo_gui.ico"))
        # Set fixed window size
        self.setFixedSize(1024, 768)  # Standard resolution that works well for forms
        self.setStyleSheet("""
            QMainWindow {
                background-color: #000000;
            }
            QLabel {
                color: white;
                font-size: 12px;
                min-width: 100px;
            }
            QMessageBox {
                background-color: #FFFFFF;
            }
            QMessageBox QLabel {
                color: #000000;
                font-size: 12px;
            }
            QMessageBox QPushButton {
                background-color: #FF0000;
                color: white;
                min-width: 65px;
                padding: 6px;
            }
            QGroupBox {
                color: white;
                border: 1px solid #FF0000;
                margin-top: 2ex;
                padding-top: 15px;
                padding: 20px;
            }
            QGroupBox::title {
                color: #FF0000;
                subcontrol-origin: margin;
                subcontrol-position: top left;
                padding: 0 5px;
                margin-top: 10px;
                font-size: 16px;
                font-weight: bold;
            }
            QPushButton {
                background-color: #FF0000;
                color: white;
                padding: 8px 15px;
                border: none;
                border-radius: 3px;
                font-size: 12px;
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
                font-size: 12px;
                min-width: 200px;
            }
            QTableWidget {
                background-color: #FFFFFF;
                border: 1px solid #FF0000;
                margin-top: 10px;
                margin-bottom: 20px;
                gridline-color: #CCCCCC;
            }
            QTableWidget::item {
                padding: 4px;
                color: #000000;
                border-bottom: 1px solid #CCCCCC;
            }
            QHeaderView::section {
                background-color: #FF0000;
                color: white;
                padding: 4px;
                border: none;
                font-size: 12px;
                font-weight: bold;
                text-align: center;
            }
            QTableWidget QTableCornerButton::section {
                background-color: #FF0000;
                border: none;
            }
        """)
        
        self.items_list = []
        self.setup_ui()

    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(30, 20, 30, 20)
        
        # Logo
        logo_frame = QFrame()
        logo_layout = QVBoxLayout(logo_frame)
        logo_label = QLabel()
        try:
            pixmap = QPixmap("img/logo_gui.png")
            scaled_pixmap = pixmap.scaled(150, 75,  # Smaller fixed size for logo
                                        Qt.AspectRatioMode.KeepAspectRatio, 
                                        Qt.TransformationMode.SmoothTransformation)
            logo_label.setPixmap(scaled_pixmap)
            logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            logo_layout.setContentsMargins(0, 5, 0, 15)
        except Exception as e:
            print(f"Error cargando el logo: {e}")
            logo_label.setText("MB Mecánica General")
            logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            logo_label.setStyleSheet("font-size: 24px; color: #FFFFFF;")
        
        logo_layout.addWidget(logo_label)
        main_layout.addWidget(logo_frame)

        # Form container
        form_container = QWidget()
        form_layout = QHBoxLayout(form_container)
        form_layout.setSpacing(20)
        
        # Datos del presupuesto
        presupuesto_group = QGroupBox("Datos del Presupuesto")
        presupuesto_layout = QVBoxLayout()
        presupuesto_layout.setSpacing(10)
        
        self.titulo_input = self.create_input_field("Título:")
        self.cliente_input = self.create_input_field("Cliente:")
        self.vehiculo_input = self.create_input_field("Vehículo:")
        self.patente_input = self.create_input_field("Patente:")
        self.kilometros_input = self.create_input_field("Kilómetros:")
        self.kilometros_input.itemAt(1).widget().setValidator(QRegularExpressionValidator(QRegularExpression(r'[0-9]*')))
        
        for widget in [self.titulo_input, self.cliente_input, 
                      self.vehiculo_input, self.patente_input, 
                      self.kilometros_input]:
            presupuesto_layout.addLayout(widget)
        
        presupuesto_group.setLayout(presupuesto_layout)
        form_layout.addWidget(presupuesto_group)
        main_layout.addWidget(form_container)

        # Items
        items_group = QGroupBox("Items")
        items_layout = QVBoxLayout()
        items_layout.setSpacing(15)
        
        # Input container for new items - Moving this ABOVE the table
        input_container = QWidget()
        input_layout = QHBoxLayout(input_container)
        input_layout.setSpacing(15)
        input_layout.setContentsMargins(0, 0, 0, 10)  # Add bottom margin
        
        # Create input fields with labels in vertical layouts
        nombre_container = QVBoxLayout()
        nombre_label = QLabel("Nombre:")
        nombre_label.setMinimumWidth(100)
        self.item_nombre = QLineEdit()
        nombre_container.addWidget(nombre_label)
        nombre_container.addWidget(self.item_nombre)
        
        cantidad_container = QVBoxLayout()
        cantidad_label = QLabel("Cantidad:")
        cantidad_label.setMinimumWidth(100)
        self.item_cantidad = QLineEdit()
        # Validador para números enteros positivos
        self.item_cantidad.setValidator(QRegularExpressionValidator(QRegularExpression(r'[1-9][0-9]*')))
        cantidad_container.addWidget(cantidad_label)
        cantidad_container.addWidget(self.item_cantidad)
        
        costo_container = QVBoxLayout()
        costo_label = QLabel("Costo Unit.:")
        costo_label.setMinimumWidth(100)
        self.item_costo = QLineEdit()
        # Validador para números decimales positivos
        self.item_costo.setValidator(QRegularExpressionValidator(QRegularExpression(r'[0-9]*\.?[0-9]+')))
        costo_container.addWidget(costo_label)
        costo_container.addWidget(self.item_costo)
        
        # Buttons container
        buttons_container = QVBoxLayout()  # Layout vertical
        buttons_container.setSpacing(15)  # Aumentar espacio entre botones
        buttons_container.setContentsMargins(0, 10, 0, 10)  # Más margen arriba y abajo
        
        # Add button
        add_button = QPushButton("Agregar Item")
        add_button.setFixedSize(120, 30)  # Tamaño fijo
        add_button.clicked.connect(self.add_item)
        add_button.setStyleSheet("""
            QPushButton {
                background-color: #28A745;
                color: white;
                border: none;
                border-radius: 4px;
                font-size: 11px;
                font-weight: bold;
                text-align: center;
                margin: 3px;
            }
            QPushButton:hover {
                background-color: #218838;
            }
            QPushButton:pressed {
                background-color: #1e7e34;
            }
        """)
        
        # Delete button
        delete_button = QPushButton("Eliminar Item")
        delete_button.setFixedSize(120, 30)  # Tamaño fijo
        delete_button.clicked.connect(self.delete_item)
        delete_button.setStyleSheet("""
            QPushButton {
                background-color: #DC3545;
                color: white;
                border: none;
                border-radius: 4px;
                font-size: 11px;
                font-weight: bold;
                text-align: center;
                margin: 3px;
            }
            QPushButton:hover {
                background-color: #C82333;
            }
            QPushButton:pressed {
                background-color: #bd2130;
            }
        """)

        # New Client button
        new_client_button = QPushButton("Nuevo Cliente")
        new_client_button.setFixedSize(120, 30)  # Tamaño fijo
        new_client_button.clicked.connect(self.clear_all_data)
        new_client_button.setStyleSheet("""
            QPushButton {
                background-color: #007BFF;
                color: white;
                border: none;
                border-radius: 4px;
                font-size: 11px;
                font-weight: bold;
                text-align: center;
                margin: 3px;
            }
            QPushButton:hover {
                background-color: #0056B3;
            }
            QPushButton:pressed {
                background-color: #004085;
            }
        """)
        
        # Contenedor para alinear los botones con más espacio
        button_alignment_container = QHBoxLayout()
        button_alignment_container.addWidget(add_button)
        button_alignment_container.addStretch()
        buttons_container.addLayout(button_alignment_container)
        
        # Agregar espacio entre botones
        buttons_container.addSpacing(5)
        
        button_alignment_container2 = QHBoxLayout()
        button_alignment_container2.addWidget(delete_button)
        button_alignment_container2.addStretch()
        buttons_container.addLayout(button_alignment_container2)
        
        # Agregar espacio entre botones
        buttons_container.addSpacing(5)
        
        button_alignment_container3 = QHBoxLayout()
        button_alignment_container3.addWidget(new_client_button)
        button_alignment_container3.addStretch()
        buttons_container.addLayout(button_alignment_container3)
        
        buttons_container.addStretch()  # Espacio flexible al final
        
        # Add widgets to layout
        input_layout.addLayout(nombre_container)
        input_layout.addLayout(cantidad_container)
        input_layout.addLayout(costo_container)
        input_layout.addLayout(buttons_container)  # Agregar el contenedor de botones directamente
        input_layout.addStretch()
        
        items_layout.addWidget(input_container)
        
        # Tabla de items
        self.items_table = QTableWidget()
        self.items_table.setColumnCount(4)  # Removida la columna del botón
        self.items_table.setHorizontalHeaderLabels(["Nombre", "Cantidad", "Costo Unit.", "Total"])
        
        # Configure table properties
        header = self.items_table.horizontalHeader()
        header.setSectionResizeMode(0, header.ResizeMode.Stretch)  # Nombre column stretches
        header.setSectionResizeMode(1, header.ResizeMode.Fixed)    # Cantidad fixed width
        header.setSectionResizeMode(2, header.ResizeMode.Fixed)    # Costo Unit. fixed width
        header.setSectionResizeMode(3, header.ResizeMode.Fixed)    # Total fixed width
        
        # Set specific column widths
        self.items_table.setColumnWidth(1, 120)  # Cantidad
        self.items_table.setColumnWidth(2, 120)  # Costo Unit.
        self.items_table.setColumnWidth(3, 120)  # Total
        
        # Configuración del scroll y altura de la tabla
        self.items_table.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.items_table.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.items_table.verticalHeader().setVisible(False)  # Hide row numbers
        self.items_table.setMinimumHeight(150)  # Reducida la altura mínima
        self.items_table.setMaximumHeight(250)  # Reducida la altura máxima
        self.items_table.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        self.items_table.setVerticalScrollMode(QTableWidget.ScrollMode.ScrollPerPixel)
        
        self.items_table.setShowGrid(True)
        self.items_table.setAlternatingRowColors(True)
        
        # Conectar el evento de cambio de celda
        self.items_table.cellChanged.connect(self.on_cell_changed)
        
        # Set table style
        self.items_table.setStyleSheet("""
            QTableWidget {
                background-color: #FFFFFF;
                border: 1px solid #FF0000;
                margin-top: 10px;
                margin-bottom: 20px;
                gridline-color: #CCCCCC;
            }
            QTableWidget::item {
                padding: 4px;
                color: #000000;
                border-bottom: 1px solid #CCCCCC;
            }
            QHeaderView::section {
                background-color: #FF0000;
                color: white;
                padding: 4px;
                border: none;
                font-size: 12px;
                font-weight: bold;
                text-align: center;
            }
            QScrollBar:vertical {
                border: none;
                background: #F0F0F0;
                width: 10px;
                margin: 0px;
            }
            QScrollBar::handle:vertical {
                background: #CCCCCC;
                min-height: 20px;
                border-radius: 5px;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)
        
        items_layout.addWidget(self.items_table)
        items_group.setLayout(items_layout)
        items_group.setContentsMargins(20, 20, 20, 30)  # Agregar margen inferior de 30px
        main_layout.addWidget(items_group)
        
        # Botón generar PDF
        generate_button = QPushButton("Generar PDF")
        generate_button.setMinimumHeight(40)
        generate_button.clicked.connect(self.generate_pdf)
        main_layout.addWidget(generate_button)

    def create_input_field(self, label_text):
        layout = QHBoxLayout()
        layout.setSpacing(10)
        label = QLabel(label_text)
        label.setMinimumWidth(100)  # Increased label width
        input_field = QLineEdit()
        input_field.setMinimumHeight(30)  # Set minimum height for input fields
        layout.addWidget(label)
        layout.addWidget(input_field)
        return layout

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
                self.show_success_message("Éxito", "Item eliminado correctamente")
        else:
            self.show_warning_message(
                "Selección Requerida",
                "Por favor seleccione un item para eliminar"
            )

    def add_item(self):
        # Validar que todos los campos estén completos
        nombre = self.item_nombre.text().strip()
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
        
        # Hacer que solo cantidad y costo sean editables
        nombre_item.setFlags(nombre_item.flags() & ~Qt.ItemFlag.ItemIsEditable)
        total_item.setFlags(total_item.flags() & ~Qt.ItemFlag.ItemIsEditable)
        
        # Establecer los items en la tabla
        self.items_table.setItem(row, 0, nombre_item)
        self.items_table.setItem(row, 1, cantidad_item)
        self.items_table.setItem(row, 2, costo_item)
        self.items_table.setItem(row, 3, total_item)
        
        # Limpiar los campos de entrada
        self.item_nombre.clear()
        self.item_cantidad.clear()
        self.item_costo.clear()
        
        # Enfocar el campo de nombre para el siguiente item
        self.item_nombre.setFocus()
        
        # Mostrar mensaje de éxito
        self.show_success_message("Éxito", "Item agregado correctamente")

    def generate_pdf(self):
        # Validar campos obligatorios antes de generar PDF
        if not self.validate_required_fields():
            return
            
        data = {
            'empresa': "MB Mecánica General",
            'titulo': self.titulo_input.itemAt(1).widget().text(),
            'cliente': self.cliente_input.itemAt(1).widget().text(),
            'vehiculo': self.vehiculo_input.itemAt(1).widget().text(),
            'patente': self.patente_input.itemAt(1).widget().text(),
            'kilometros': self.kilometros_input.itemAt(1).widget().text(),
            'items': self.items_list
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
        if not self.titulo_input.itemAt(1).widget().text().strip():
            self.show_warning_message(
                "Campo Requerido",
                "Por favor ingrese el título del presupuesto"
            )
            self.titulo_input.itemAt(1).widget().setFocus()
            return False

        # Validar cliente
        if not self.cliente_input.itemAt(1).widget().text().strip():
            self.show_warning_message(
                "Campo Requerido",
                "Por favor ingrese el nombre del cliente"
            )
            self.cliente_input.itemAt(1).widget().setFocus()
            return False

        # Validar vehículo
        if not self.vehiculo_input.itemAt(1).widget().text().strip():
            self.show_warning_message(
                "Campo Requerido",
                "Por favor ingrese el vehículo"
            )
            self.vehiculo_input.itemAt(1).widget().setFocus()
            return False

        # Validar patente
        if not self.patente_input.itemAt(1).widget().text().strip():
            self.show_warning_message(
                "Campo Requerido",
                "Por favor ingrese la patente del vehículo"
            )
            self.patente_input.itemAt(1).widget().setFocus()
            return False

        # Validar kilómetros
        if not self.kilometros_input.itemAt(1).widget().text().strip():
            self.show_warning_message(
                "Campo Requerido",
                "Por favor ingrese los kilómetros"
            )
            self.kilometros_input.itemAt(1).widget().setFocus()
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
                    [Paragraph("<para fontSize=14><b>MB MECÁNICA GENERAL</b></para>", styles['Normal'])],
                    [Paragraph("<para fontSize=11>Matias Battagion</para>", styles['Normal'])],
                    [Paragraph("<para fontSize=11>Almirante Brown 838, Tupungato, Mendoza</para>", styles['Normal'])],
                    [Paragraph("<para fontSize=11>+5492622408844</para>", styles['Normal'])]
                ]
                header_table = Table([[None, Table(company_info, colWidths=[300])]], 
                                   colWidths=[144, 380])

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

    def on_cell_changed(self, row, column):
        # Evitar recursión infinita
        self.items_table.cellChanged.disconnect(self.on_cell_changed)
        
        try:
            # Procesar cambios en cantidad o precio
            if column in [1, 2]:  # Columnas de cantidad o precio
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
            self.titulo_input.itemAt(1).widget().clear()
            self.cliente_input.itemAt(1).widget().clear()
            self.vehiculo_input.itemAt(1).widget().clear()
            self.patente_input.itemAt(1).widget().clear()
            self.kilometros_input.itemAt(1).widget().clear()
            
            # Clear item input fields
            self.item_nombre.clear()
            self.item_cantidad.clear()
            self.item_costo.clear()
            
            # Clear items table
            self.items_table.setRowCount(0)
            self.items_list.clear()
            
            # Focus en el primer campo
            self.titulo_input.itemAt(1).widget().setFocus()
            
            self.show_success_message("Éxito", "Todos los datos han sido borrados.")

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
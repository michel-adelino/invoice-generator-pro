from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                            QHBoxLayout, QLabel, QLineEdit, QPushButton, 
                            QTableWidget, QTableWidgetItem, QMessageBox, 
                            QFrame, QGroupBox, QHeaderView)
from PyQt6.QtGui import QPixmap, QFont
from PyQt6.QtCore import Qt
import sys
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, Image

class PresupuestoApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("MB Mecánica General - Generador de Presupuestos")
        self.setStyleSheet("""
            QMainWindow {
                background-color: #000000;
            }
            QLabel {
                color: #FFFFFF;
                font-size: 14px;
                min-width: 100px;
            }
            QGroupBox {
                color: #FFFFFF;
                border: 2px solid #FF0000;
                margin-top: 30px;
                padding: 30px;
                font-size: 14px;
            }
            QGroupBox::title {
                color: #FF0000;
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
                font-size: 16px;
                font-weight: bold;
            }
            QPushButton {
                background-color: #FF0000;
                color: #FFFFFF;
                padding: 10px;
                border: none;
                border-radius: 5px;
                min-height: 40px;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #CC0000;
            }
            QLineEdit {
                padding: 12px;
                border: 2px solid #FF0000;
                border-radius: 5px;
                background-color: #FFFFFF;
                color: #000000;
                min-height: 35px;
                font-size: 14px;
                margin: 5px;
            }
            QTableWidget {
                background-color: #FFFFFF;
                border: 2px solid #FF0000;
                gridline-color: #FF0000;
                color: #000000;
                font-size: 14px;
            }
            QHeaderView::section {
                background-color: #FF0000;
                color: #FFFFFF;
                padding: 10px;
                border: none;
                font-size: 14px;
                font-weight: bold;
                min-height: 35px;
            }
            QTableWidget::item {
                color: #000000;
                padding: 8px;
                min-height: 35px;
            }
        """)
        
        self.items_list = []
        self.setup_ui()

    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(30)
        main_layout.setContentsMargins(20, 20, 20, 20)
        
        # Logo
        logo_frame = QFrame()
        logo_layout = QVBoxLayout(logo_frame)
        logo_label = QLabel()
        try:
            pixmap = QPixmap("logo_gui.png")
            scaled_pixmap = pixmap.scaled(250, 100, 
                                        Qt.AspectRatioMode.KeepAspectRatio, 
                                        Qt.TransformationMode.SmoothTransformation)
            logo_label.setPixmap(scaled_pixmap)
            logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            logo_layout.setContentsMargins(0, 10, 0, 20)
        except Exception as e:
            print(f"Error cargando el logo: {e}")
            logo_label.setText("MB Mecánica General")
            logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            logo_label.setStyleSheet("font-size: 24px; color: #FFFFFF;")
        
        logo_layout.addWidget(logo_label)
        main_layout.addWidget(logo_frame)

        # Datos de la empresa
        empresa_group = QGroupBox("Datos de la Empresa")
        empresa_layout = QVBoxLayout()
        empresa_layout.setSpacing(15)
        empresa_layout.setContentsMargins(20, 30, 20, 20)
        
        self.fecha_input = self.create_input_field("Fecha:")
        self.email_input = self.create_input_field("Email:")
        self.contacto_input = self.create_input_field("Contacto:")
        self.direccion_input = self.create_input_field("Dirección:")
        
        for widget in [self.fecha_input, self.email_input, 
                      self.contacto_input, self.direccion_input]:
            empresa_layout.addLayout(widget)
        
        empresa_group.setLayout(empresa_layout)
        main_layout.addWidget(empresa_group)

        # Datos del presupuesto
        presupuesto_group = QGroupBox("Datos del Presupuesto")
        presupuesto_layout = QVBoxLayout()
        presupuesto_layout.setSpacing(15)
        presupuesto_layout.setContentsMargins(20, 30, 20, 20)
        
        self.titulo_input = self.create_input_field("Título:")
        self.cliente_input = self.create_input_field("Cliente:")
        self.estatus_input = self.create_input_field("Estatus:")
        
        for widget in [self.titulo_input, self.cliente_input, self.estatus_input]:
            presupuesto_layout.addLayout(widget)
        
        presupuesto_group.setLayout(presupuesto_layout)
        main_layout.addWidget(presupuesto_group)

        # Items
        items_group = QGroupBox("Items")
        items_layout = QVBoxLayout()
        items_layout.setSpacing(20)
        items_layout.setContentsMargins(20, 30, 20, 20)
        
        # Tabla con más espacio
        self.items_table = QTableWidget()
        self.items_table.setColumnCount(4)
        self.items_table.setHorizontalHeaderLabels(["Nombre", "Cantidad", "Costo Unit.", "Total"])
        self.items_table.verticalHeader().setDefaultSectionSize(30)
        self.items_table.horizontalHeader().setMinimumSectionSize(100)
        header = self.items_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        for i in range(1, 4):
            header.setSectionResizeMode(i, QHeaderView.ResizeMode.ResizeToContents)
        
        items_layout.addWidget(self.items_table)
        
        # Espacio antes de los campos de entrada
        items_layout.addSpacing(15)
        
        # Campos para nuevo item con más espacio
        new_item_layout = QHBoxLayout()
        new_item_layout.setSpacing(10)
        
        self.item_nombre = QLineEdit()
        self.item_cantidad = QLineEdit()
        self.item_costo = QLineEdit()
        add_button = QPushButton("Agregar Item")
        add_button.clicked.connect(self.add_item)
        
        self.item_nombre.setPlaceholderText("Nombre")
        self.item_cantidad.setPlaceholderText("Cantidad")
        self.item_costo.setPlaceholderText("Costo")
        
        for widget in [self.item_nombre, self.item_cantidad, 
                      self.item_costo, add_button]:
            new_item_layout.addWidget(widget)
        
        items_layout.addLayout(new_item_layout)
        items_group.setLayout(items_layout)
        main_layout.addWidget(items_group)

        # Botón generar PDF con más espacio arriba
        main_layout.addSpacing(20)
        generate_button = QPushButton("Generar PDF")
        generate_button.clicked.connect(self.generate_pdf)
        generate_button.setMinimumHeight(50)
        main_layout.addWidget(generate_button)

        self.setMinimumSize(800, 800)

    def create_input_field(self, label_text):
        layout = QHBoxLayout()
        layout.setContentsMargins(5, 8, 5, 8)
        layout.setSpacing(15)
        label = QLabel(label_text)
        label.setMinimumWidth(120)
        input_field = QLineEdit()
        input_field.setMinimumHeight(35)
        layout.addWidget(label)
        layout.addWidget(input_field)
        return layout

    def add_item(self):
        try:
            nombre = self.item_nombre.text()
            cantidad = float(self.item_cantidad.text())
            costo = float(self.item_costo.text())
            total = cantidad * costo
            
            item = {
                'nombre': nombre,
                'cantidad': cantidad,
                'costo': costo,
                'total': total
            }
            
            self.items_list.append(item)
            
            row = self.items_table.rowCount()
            self.items_table.insertRow(row)
            self.items_table.setItem(row, 0, QTableWidgetItem(nombre))
            self.items_table.setItem(row, 1, QTableWidgetItem(f"{cantidad:.2f}"))
            self.items_table.setItem(row, 2, QTableWidgetItem(f"${costo:,.2f}"))
            self.items_table.setItem(row, 3, QTableWidgetItem(f"${total:,.2f}"))
            
            self.item_nombre.clear()
            self.item_cantidad.clear()
            self.item_costo.clear()
            
        except ValueError:
            QMessageBox.critical(self, "Error", 
                               "Por favor ingrese valores numéricos válidos para cantidad y costo")

    def generate_pdf(self):
        data = {
            'fecha': self.fecha_input.itemAt(1).widget().text(),
            'empresa': "MB Mecánica General",
            'email': self.email_input.itemAt(1).widget().text(),
            'nombre_contacto': self.contacto_input.itemAt(1).widget().text(),
            'direccion': self.direccion_input.itemAt(1).widget().text(),
            'titulo': self.titulo_input.itemAt(1).widget().text(),
            'cliente': self.cliente_input.itemAt(1).widget().text(),
            'estatus': self.estatus_input.itemAt(1).widget().text(),
            'items': self.items_list
        }
        
        try:
            self.generate_pdf_file(data)
            QMessageBox.information(self, "Éxito", 
                                  "PDF generado exitosamente como 'presupuesto.pdf'")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al generar PDF: {str(e)}")

    def generate_pdf_file(self, data):
        doc = SimpleDocTemplate(
            "presupuesto.pdf",
            pagesize=letter,
            rightMargin=72,
            leftMargin=72,
            topMargin=72,
            bottomMargin=72
        )
        
        styles = getSampleStyleSheet()
        elements = []
        
        # Logo
        try:
            logo = Image('logo.png', width=2*inch, height=1*inch)
            elements.append(logo)
            elements.append(Spacer(1, 20))
        except:
            pass
        
        # [Resto del código de generación de PDF igual que en la versión original]
        # ... 

def main():
    app = QApplication(sys.argv)
    window = PresupuestoApp()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
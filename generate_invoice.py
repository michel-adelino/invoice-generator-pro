from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, Image
from datetime import datetime

def get_user_input():
    print("\n=== Ingrese los datos del presupuesto ===")
    
    # Datos de la empresa
    fecha = input("Fecha (DD/MM/YYYY): ")
    empresa = input("Nombre de la empresa: ")
    email = input("Email: ")
    nombre_contacto = input("Nombre de contacto: ")
    direccion = input("Dirección: ")
    
    # Datos del presupuesto
    titulo = input("\nTítulo del presupuesto: ")
    cliente = input("Cliente: ")
    estatus = input("Estatus: ")
    
    # Items del presupuesto
    items = []
    while True:
        print("\nIngrese los items (deje el nombre en blanco para terminar):")
        nombre = input("Nombre del item: ")
        if not nombre:
            break
        
        # Validación para la cantidad
        while True:
            try:
                cantidad = float(input("Cantidad: "))
                break
            except ValueError:
                print("Error: Por favor ingrese un número válido para la cantidad")
        
        # Validación para el costo
        while True:
            try:
                costo = float(input("Costo unitario: $"))
                break
            except ValueError:
                print("Error: Por favor ingrese un número válido para el costo")
        
        items.append({
            'nombre': nombre,
            'cantidad': cantidad,
            'costo': costo,
            'total': cantidad * costo
        })
    
    return {
        'fecha': fecha,
        'empresa': empresa,
        'email': email,
        'nombre_contacto': nombre_contacto,
        'direccion': direccion,
        'titulo': titulo,
        'cliente': cliente,
        'estatus': estatus,
        'items': items
    }

def generate_pdf(data):
    doc = SimpleDocTemplate(
        "presupuesto.pdf",
        pagesize=letter,
        rightMargin=72,
        leftMargin=72,
        topMargin=72,
        bottomMargin=72
    )
    
    # Estilos
    styles = getSampleStyleSheet()
    elements = []
    
    # Agregar logo
    try:
        logo = Image('logo.png', width=2*inch, height=1*inch)
        elements.append(logo)
        elements.append(Spacer(1, 20))
    except:
        print("Advertencia: No se pudo cargar el logo")
    
    # Información de la empresa
    elements.append(Paragraph(data['fecha'], styles['Normal']))
    elements.append(Paragraph(data['empresa'], styles['Normal']))
    elements.append(Paragraph(data['email'], styles['Normal']))
    elements.append(Paragraph(data['nombre_contacto'], styles['Normal']))
    elements.append(Paragraph(data['direccion'], styles['Normal']))
    elements.append(Spacer(1, 20))
    
    # Título y detalles del presupuesto
    elements.append(Paragraph(data['titulo'], styles['Heading1']))
    elements.append(Paragraph(f"Cliente: {data['cliente']}", styles['Normal']))
    elements.append(Paragraph(f"Estatus: {data['estatus']}", styles['Normal']))
    elements.append(Spacer(1, 20))
    
    # Tabla de items
    table_data = [['NOMBRE', 'CANTIDAD', 'COSTO UNI', 'Total']]
    total = 0
    
    for item in data['items']:
        table_data.append([
            item['nombre'],
            f"{item['cantidad']:.2f} Unidad",
            f"${item['costo']:,.2f}",
            f"${item['total']:,.2f}"
        ])
        total += item['total']
    
    # Agregar tabla
    table = Table(table_data, colWidths=[4*inch, 1*inch, 1.25*inch, 1.25*inch])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.black),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.white),
        ('TEXTCOLOR', (0, 1), (-1, -1), colors.black),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 10),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('ALIGN', (1, 1), (-1, -1), 'RIGHT'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    elements.append(table)
    
    # Total
    elements.append(Spacer(1, 20))
    elements.append(Paragraph(f"Total Neto: ${total:,.2f}", styles['Heading2']))
    
    # Términos y condiciones
    elements.append(Spacer(1, 20))
    elements.append(Paragraph("Terminos y Condiciones", styles['Heading2']))
    
    # Generar PDF
    doc.build(elements)
    print("\nPDF generado exitosamente como 'presupuesto.pdf'")

def main():
    print("=== Generador de Presupuestos ===")
    data = get_user_input()
    generate_pdf(data)

if __name__ == "__main__":
    main() 
# 🎯 MB Mecánica General - Invoice Generator Pro

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![PyQt6](https://img.shields.io/badge/PyQt6-6.6.1+-green.svg)](https://www.riverbankcomputing.com/software/pyqt/)
[![ReportLab](https://img.shields.io/badge/ReportLab-4.1.0+-orange.svg)](https://www.reportlab.com/)
[![License](https://img.shields.io/badge/License-Proprietary-red.svg)](LICENSE)

> Professional desktop application for generating invoices and budgets for MB Mecánica General. Features an intuitive GUI with automatic calculations, PDF generation, and budget management. **This project is part of my professional portfolio to demonstrate my development skills and practices.**

## 📋 Table of Contents

- [✨ Features](#-features)
- [🛠️ Technologies](#️-technologies)
- [📦 Installation](#-installation)
- [🎮 Usage](#-usage)
- [🏗️ Project Structure](#️-project-structure)
- [🧪 Testing](#-testing)
- [📄 License](#-license)

## ✨ Features

### 🎯 Core Functionality
- **Professional Invoice Generation**: Create detailed invoices with company branding
- **Automatic Calculations**: Real-time total calculations with tax and discount support
- **PDF Export**: Generate professional PDF documents using ReportLab
- **Data Validation**: Comprehensive input validation for dates, emails, and amounts
- **Item Management**: Add, edit, and remove line items with quantity and cost tracking
- **Budget Storage**: Automatic saving of generated budgets in organized directory structure

### 🎨 User Experience
- **Intuitive GUI**: Clean and professional PyQt6-based interface
- **Real-time Validation**: Visual feedback for data entry with color-coded validation
- **Responsive Design**: Adaptive layout that works across different screen sizes
- **Error Handling**: Comprehensive error management with user-friendly messages
- **Professional Styling**: Modern UI with consistent branding and visual hierarchy

## 🛠️ Technologies

### Frontend
| Technology | Version | Purpose |
|------------|---------|---------|
| [PyQt6](https://www.riverbankcomputing.com/software/pyqt/) | 6.6.1+ | Modern GUI framework for desktop applications |
| [Pillow](https://python-pillow.org/) | 10.0.0+ | Image processing and logo handling |

### Backend
| Technology | Version | Purpose |
|------------|---------|---------|
| [Python](https://www.python.org/) | 3.9+ | Core programming language |
| [ReportLab](https://www.reportlab.com/) | 4.1.0+ | Professional PDF generation |
| [PyQt6-Qt6](https://www.riverbankcomputing.com/software/pyqt/) | 6.4.0+ | Qt6 bindings for PyQt6 |

### Development Tools
- **PyInstaller**: 6.3.0+ for creating standalone executables
- **Virtual Environment**: Isolated Python environment management

## 📦 Installation

### Prerequisites
- Python 3.9 or higher
- pip package manager
- Git (for cloning the repository)

### Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/invoice-generator-pro.git
   cd invoice-generator-pro
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python generate_invoice_gui.py
   ```

5. **Access the application**
   - The GUI will open automatically after running the script
   - Generated PDFs are saved in the `Presupuestos/` directory

## 🎮 Usage

### Getting Started
1. **Launch the Application**: Run `python generate_invoice_gui.py`
2. **Enter Client Information**: Fill in client name, email, and date
3. **Add Line Items**: Click "Agregar Item" to add products/services
4. **Review Totals**: Automatic calculations update in real-time
5. **Generate PDF**: Click "Generar Presupuesto" to create the final document

### Key Features Usage

#### Adding Line Items
```python
# The application automatically handles:
# - Quantity validation (positive integers)
# - Cost formatting (currency with 2 decimal places)
# - Total calculations (quantity × cost)
# - Subtotal, tax, and final total computation
```

#### Date Validation
```python
# Automatic date formatting and validation:
# - Format: DD/MM/YYYY
# - Real-time validation with visual feedback
# - Leap year support
# - Invalid date prevention
```

#### PDF Generation
```python
# Professional PDF features:
# - Company logo integration
# - Professional typography
# - Automatic page layout
# - Consistent branding
```

## 🏗️ Project Structure

```
invoice-generator-pro/
├── 📁 .github/                 # GitHub workflows and templates
├── 📁 img/                     # Application images and assets
│   ├── 🖼️ logo.png            # Company logo for PDF generation
│   └── 🖼️ logo_gui.png        # Logo for GUI interface
├── 📁 Presupuestos/            # Generated PDF storage
│   └── 📄 *.pdf               # Generated budget documents
├── 📁 resources/               # Application resources
│   ├── 🖼️ logo.png            # Resource logo files
│   └── 🖼️ logo_gui.png        # GUI logo resources
├── 📁 venv/                    # Python virtual environment
├── 📄 .gitignore              # Git ignore patterns
├── 📄 generate_invoice_gui.py # Main application file (1409 lines)
├── 📄 requirements.txt        # Python dependencies
└── 📄 README.md               # Project documentation
```

## 🧪 Testing

### Running Tests
```bash
# The application includes comprehensive error handling
# Test different scenarios:
python generate_invoice_gui.py
```

### Test Coverage
- ✅ **Input Validation**: Date, email, and numeric input validation
- ✅ **Error Handling**: Comprehensive exception management
- ✅ **PDF Generation**: ReportLab integration testing
- ✅ **GUI Functionality**: PyQt6 widget interaction testing
- ✅ **Data Persistence**: File generation and storage testing

## 📄 License

This project is proprietary software. All rights reserved. This code is made publicly available solely for portfolio demonstration purposes. See the [LICENSE](LICENSE) file for full terms and restrictions.

---

<div align="center">
  <p>
    <a href="#-mb-mecánica-general---invoice-generator-pro">Back to top</a>
  </p>
</div> 
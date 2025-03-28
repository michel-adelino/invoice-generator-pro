from setuptools import setup, find_packages

setup(
    name="mb-mecanica-presupuestos",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        'PyQt6',
        'reportlab',
    ],
    entry_points={
        'console_scripts': [
            'mb-mecanica=generate_invoice_gui:main',
        ],
    },
    author="Matias Battagion",
    author_email="matiasbattagion@gmail.com",
    description="Sistema de generación de presupuestos para MB Mecánica General",
    long_description=open('README.md').read(),
    long_description_content_type="text/markdown",
    keywords="presupuestos, mecánica, facturación",
    url="https://github.com/tuusuario/mb-mecanica-presupuestos",
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires='>=3.8',
) 
<p align="center">
  <img src="assets/cover.png" alt="QR Generator Banner" style="width:100%">
</p>

<div align="center">
  <h1><span style="color: rgb(223, 90, 128);">Genera códigos QR personalizados con logos opcionales usando Python</span></h1>

  <hr style="border:none; height:0.3px; background-color:#777; width:65%; margin:30px auto 35px auto;">

  <p>
    <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white" alt="Python"></a>
    <a href="https://pypi.org/project/Pillow/"><img src="https://img.shields.io/badge/Pillow-F0E68C?style=flat&logo=python&logoColor=white" alt="Pillow"></a>
    <a href="https://pypi.org/project/qrcode/"><img src="https://img.shields.io/badge/qrcode-000000?style=flat&logo=python&logoColor=white" alt="qrcode"></a>
    <a href="https://git-scm.com/"><img src="https://img.shields.io/badge/Git-F05032?style=flat&logo=git&logoColor=white" alt="Git"></a>
    <a href="https://github.com/"><img src="https://img.shields.io/badge/GitHub-181717?style=flat&logo=github&logoColor=white" alt="GitHub"></a>
    <a href="https://www.markdownguide.org/"><img src="https://img.shields.io/badge/Markdown-000000?style=flat&logo=markdown&logoColor=white" alt="Markdown"></a>
  </p>

  <p>
    <a href="## 📄 Descripción">Descripción</a> •
    <a href="## 📂 Estructura del Repositorio">Estructura</a> • 
    <a href="## ⚙️ Requisitos">Requisitos</a> • 
    <a href="## 💻 Instalación">Instalación</a> • 
    <a href="## 🚀 Uso">Uso</a> • 
    <a href="## 📝 Notas">Notas</a> • 
    <a href="## 📌 Opcional">Opcional</a> •
    <a href="## 📬 Contacto">Contacto</a>
  </p>
</div>








<br>

---

## 📄 Descripción

Un script simple en Python para generar **códigos QR personalizados**, ya sea **simples** o **con un logo en el centro**.  
Los usuarios pueden elegir el **color del código QR**, el **color de fondo** y opcionalmente agregar un **logo circular** con tamaño configurable.  
El script es interactivo y se ejecuta directamente desde la terminal, sin necesidad de conocimientos de programación.






<br>

---

## 📂 Estructura del Repositorio

```plaintext                    
qr-generator/
├── assets               # Imagen de portada y otros recursos
├── examples             # Ejemplos de códigos QR generados
├── qr_generator.py      # Script principal en Python
├── QRs                  # Carpeta donde se guardan los códigos QR generados
│   ├── qr_logo.png
│   └── qr_simple.png
├── README.md            # Documentación del proyecto
└── requirements.txt     # Dependencias de Python
```






<br>

---

## ⚙️ Requisitos

* Python 3.8 o superior
* [Pillow](https://pypi.org/project/Pillow/) para procesamiento de imágenes
* [qrcode](https://pypi.org/project/qrcode/) para generar códigos QR

Todos los demás módulos (`os`, `input`, `pathlib`) están incluidos en la biblioteca estándar de Python.






<br>

---

## 💻 Instalación

Puedes instalar y ejecutar el proyecto usando **entorno virtual de Python** o **Conda**. Ambas opciones son válidas; elige la que prefieras.




### 🔹 Opción 1: Instalación con entorno virtual de Python (recomendada)

1. **Clonar el repositorio:**

```bash
git clone https://github.com/tu-usuario/gif-generator.git
cd gif-generator
```

2. **Crear un entorno virtual:**

```bash
python3 -m venv venv
```

3. **Activar el entorno virtual:**

```bash
# macOS / Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

4. **Instalar dependencias:**

```bash
pip install -r requirements.txt
```

> ⚠️ Actualmente, `requirements.txt` solo especifica la versión de Python, ya que el proyecto utiliza únicamente librerías estándar.




### 🔹 Opción 2: Instalación usando Conda

1. **Crear un entorno Conda:**

```bash
conda create -n qr-generator python=3.12
```

2. **Activar el entorno:**

```bash
conda activate qr-generator
```

3. **Instalar dependencias:**

```bash
pip install -r requirements.txt
```

> Con cualquiera de las dos opciones, ya se podrá ejecutar el script principal.






<br>

---

## 🚀 Uso

Ejecuta el script:

```bash
python qr_generator.py
```

El script te pedirá que ingreses:

```
¿ Qué tipo de código QR deseas generar? 
  1) Simple
  2) Con logo
```

* **URL**: el enlace o texto que deseas codificar en el QR.
* **Colores**: códigos hexadecimales para el código QR y el fondo. Presiona **Enter** para usar los valores por defecto (`#000000` QR, `#FFFFFF` fondo).
* **Logo (opcional)**: si eliges un QR con logo, proporciona la ruta del archivo y el tamaño relativo (por defecto: 0.23).

**Ejemplo de interacción:**

```
📌 Seleccionar tipo de QR: 2
📌 Introducir URL: https://github.com/adrichez/GenoScribe
📌 Color del código (por defecto #000000): 
📌 Color de fondo (por defecto #FFFFFF): 
📌 Ruta del logo: Logos/logo.png
📌 Tamaño del logo (por defecto 0.23): 
```

* Los códigos QR se guardan automáticamente en la carpeta `QRs/`.
* Ejemplo de QR simple: `QRs/qr_simple.png`
* Ejemplo de QR con logo: `QRs/qr_logo.png`






<br>

---

## 📝 Notas

* Presiona **Enter** para usar los colores o tamaño de logo por defecto.
* El script elimina automáticamente las comillas de las rutas si se ingresan.
* Los logos se redimensionan y recortan a una **forma circular** para encajar en el QR.
* Compatible con formatos de imagen estándar reconocidos por Pillow (PNG, JPG, etc.).






<br>

---

## 📌 Opcional

Para hacer que el script sea ejecutable directamente (macOS/Linux):

```bash
chmod +x qr_generator.py
./qr_generator.py
```






<br>

---

## 📬 Contacto

Si quieres contactar conmigo:  

- 📧 Email: [asanca33@gmail.com](mailto:asanca33@gmail.com)  
- 📞 Teléfono: [+34 673 49 99 51](tel:+34673499951)  
- 📍 Ubicación: Granada, España.

¡Estaré encantado de ayudarte con cualquier duda o sugerencia! 😊

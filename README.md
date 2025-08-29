# proyecto-analisis_algoritmos-2025_2

# Análisis de Similitud de Textos en Artículos Científicos

Este proyecto implementa y compara algoritmos clásicos y de Inteligencia Artificial para analizar la similitud textual entre los resúmenes (*abstracts*) de artículos científicos. La estructura está diseñada para ser modular, escalable y fácil de mantener.

---

## 📂 Estructura del Proyecto

El código está organizado por funcionalidad para facilitar su mantenimiento y escalabilidad. La estructura está adaptada a las necesidades específicas de este problema.

nuevo_proyecto_analisis/
├── data/
│   ├── raw/              # Archivos BibTeX/RIS originales 

│   ├── processed/        # Dataset unificado y limpio 


│   └── results/
│       ├── sorting/      # Gráficos de rendimiento de ordenamiento 

│       └── clustering/   # Dendrogramas y resultados de clustering 


│
├── src/
│   ├── algorithms/       # Implementaciones puras de los algoritmos 


│   │   ├── sorting/
│   │   └── clustering/
│   │
│   ├── analysis/         # Módulos que usan los algoritmos para analizar datos 


│   │   ├── sorting_performance.py
│   │   └── clustering_analysis.py
│   │
│   ├── processing/       # Módulos para leer, limpiar y preparar los datos 


│   │   ├── data_reader.py
│   │   ├── data_cleaner.py
│   │   └── text_preprocessor.py
│   │
│   ├── visualization/    # Generación de gráficos y visualizaciones 


│   │   └── plotter.py
│   │
│   └── main.py           # Punto de entrada que orquesta todo el proceso 


│
├── requirements.txt      # Lista de dependencias de Python 

└── README.md             # Documentación del proyecto 


---

## 🛠️ Dependencias y Herramientas

A continuación se detallan las librerías clave utilizadas en el proyecto y su función.

### Manipulación y Lectura de Datos
* **pandas**: Es la librería estándar para la manipulación y el análisis de datos en Python. Se utiliza para limpiar datos (`df.dropna()`), eliminar duplicados (`df.drop_duplicates()`) y calcular estadísticas básicas (`df.groupby()`). Su estructura principal es el DataFrame.
* **bibtexparser**: Librería especializada para leer archivos de bibliografía en formato `.bib`. Convierte cada entrada del archivo en un diccionario de Python para una fácil manipulación.

### Computación Científica y Machine Learning
* **numpy**: Librería fundamental para la computación numérica que proporciona un objeto de array multidimensional eficiente. Es la base para las operaciones matriciales requeridas en el clustering.
* **scikit-learn**: Una de las librerías más importantes para Machine Learning en Python. Se utiliza para:
    * **Procesamiento de texto**: Convertir resúmenes en vectores numéricos usando técnicas como **TF-IDF** (`TfidfVectorizer`).
    * **Clustering**: Contiene implementaciones optimizadas de algoritmos como `AgglomerativeClustering`.
    * **Métricas**: Calcula eficientemente la distancia (`pairwise_distances`) entre documentos.
* **scipy**: Librería para computación científica. Su módulo `scipy.cluster.hierarchy` es esencial para el clustering jerárquico, permitiendo generar la matriz de enlaces (`linkage`) y dibujar el dendrograma (`dendrogram`).

### Procesamiento de Lenguaje Natural (PLN)
* **nltk (Natural Language Toolkit)**: Se usa para limpiar el texto de los resúmenes antes de la vectorización. Las tareas incluyen:
    * **Tokenization**: Dividir texto en palabras.
    * **Stop Words Removal**: Eliminar palabras comunes sin significado.
    * **Stemming/Lemmatization**: Reducir palabras a su raíz.
* **regex**: Implementación avanzada de expresiones regulares para la normalización y limpieza de texto.

### Visualización de Datos
* **matplotlib**: La librería más popular para crear gráficos estáticos. Se utiliza para generar gráficos de barras, diagramas de rendimiento y dendrogramas.
* **seaborn**: Basada en matplotlib, permite crear visualizaciones estadísticas de alta calidad, como mapas de calor y gráficos de distribución.

### Web Scraping
* **selenium**: Permite controlar un navegador web mediante código para interactuar con sitios web complejos que cargan contenido dinámicamente con JavaScript.
* **webdriver-manager**: Gestiona la descarga y configuración del driver del navegador.

### Modelos de Similitud Basados en IA
* **gensim**: Implementa el algoritmo de similitud basado en **Word2Vec/GloVe**, proporcionando acceso a modelos pre-entrenados de *embedding* de palabras.
* **sentence-transformers**: Simplifica el uso de modelos **BERT** para generar *embeddings* densos de frases o párrafos completos, capturando mejor el contexto.
* **torch** y **transformers**: Dependencias de `sentence-transformers` que proporcionan el *backend* de aprendizaje profundo (PyTorch) y el acceso a cientos de modelos de lenguaje de última generación de Hugging Face.

---

## 🤖 Explicación del Análisis de Similitud

El núcleo del proyecto es la comparación de diferentes enfoques para medir la similitud textual.

### Algoritmos Clásicos

Estos métodos se basan en estadísticas y propiedades directas del texto.

* **Distancia de Levenshtein (Edit Distance)**
    * **Funcionamiento**: Mide el número mínimo de ediciones (inserciones, eliminaciones, sustituciones) para transformar un texto en otro.
    * **Enfoque matemático**: Usa programación dinámica para construir una matriz de distancias. La similitud se normaliza como `1 - (distancia / max(len(text1), len(text2)))`.
    * **Ideal para**: Detectar errores tipográficos y variaciones ortográficas.

* **Similitud de Jaccard**
    * **Funcionamiento**: Mide la proporción de palabras compartidas entre dos textos.
    * **Enfoque matemático**: `J(A,B) = |A ∩ B| / |A ∪ B|`, donde A y B son conjuntos de palabras.
    * **Ideal para**: Detectar contenido compartido ignorando el orden y la frecuencia de las palabras.

* **Similitud del Coseno con TF-IDF**
    * **Funcionamiento**: Representa los textos como vectores TF-IDF y mide el coseno del ángulo entre ellos.
    * **Enfoque matemático**: Pondera las palabras por su importancia relativa (TF: frecuencia de término, IDF: frecuencia inversa de documento). La similitud es `cos(θ) = (A·B) / (||A||·||B||)`.
    * **Ideal para**: Comparar documentos de diferente longitud, teniendo en cuenta la importancia de cada palabra.

* **Similitud de Jaro-Winkler**
    * **Funcionamiento**: Mide la similitud basándose en caracteres comunes y su orden, dando más peso a los prefijos que coinciden.
    * **Enfoque matemático**: Es una mejora sobre la similitud de Jaro, que ajusta la puntuación positivamente para cadenas que comparten un prefijo común de hasta 4 caracteres.
    * **Ideal para**: Comparar nombres o términos cortos donde las coincidencias iniciales son muy relevantes.

### Algoritmos Basados en IA

Estos métodos utilizan modelos de aprendizaje profundo para capturar el significado semántico.

* **Word Embeddings (Word2Vec/GloVe)**
    * **Funcionamiento**: Representa cada palabra como un vector denso en un espacio semántico, capturando relaciones conceptuales.
    * **Enfoque técnico**: Para un texto completo, se promedian los vectores de todas sus palabras y luego se calcula la similitud del coseno entre los vectores promedio de dos textos.
    * **Ideal para**: Identificar similitud conceptual aunque los textos no compartan las mismas palabras.

* **Sentence Transformers (BERT)**
    * **Funcionamiento**: Utiliza modelos Transformer para generar un único vector (*embedding*) contextualizado para un texto completo.
    * **Enfoque técnico**: El modelo procesa el texto teniendo en cuenta el contexto completo y las relaciones entre palabras, generando un embedding único para toda la frase.
    * **Ideal para**: Capturar matices y significados complejos, entendiendo la semántica de frases enteras.

### Diferencias Clave: Clásicos vs. IA

| Característica | Algoritmos Clásicos | Algoritmos de IA |
| :--- | :--- | :--- |
| **Representación** | Conjuntos de palabras o vectores de frecuencia. | Vectores densos que capturan significado semántico. |
| **Contexto** | No lo consideran o lo hacen de forma limitada. | Entienden el contexto de las palabras, especialmente BERT. |
| **Sinónimos** | No reconocen sinónimos ni relaciones semánticas. | Detectan similitud entre textos con palabras diferentes pero relacionadas. |
| **Recursos** | Generalmente más rápidos y con menores requisitos computacionales. | Requieren más recursos computacionales y pueden ser más lentos. |

---

## ⚙️ Uso del Sistema

### Web Scraping con Login

Dado que el acceso a bases de datos a menudo requiere autenticación, se recomienda un **enfoque semi-automático** para el scraping:

1.  **Inicio Manual**: El script abre el navegador y te dirige a la página de login.
2.  **Pausa para Autenticación**: El script se detiene, esperando que introduzcas manualmente tu usuario y contraseña.
3.  **Reanudación Automática**: Una vez que has iniciado sesión, presionas "Enter" en la terminal, y el script continúa con las búsquedas y descargas de forma automatizada.

Este método es **seguro** (no almacena credenciales), **robusto** (evita flujos de login complejos) y **cumple las normas** (es menos probable que se detecte como actividad maliciosa).

### Cómo Ejecutar el Análisis

1.  **Preparar los Datos**: Primero, ejecuta el pipeline principal para obtener los datos de los artículos y generar el archivo CSV.
2.  **Ejecutar el Analizador**: A continuación, ejecuta el script de análisis de similitud.
3.  **Seguir las Instrucciones**: La interfaz de línea de comandos te guiará para seleccionar los artículos que deseas comparar y los algoritmos que quieres utilizar.
4.  **Revisar los Resultados**: Los resultados, incluyendo matrices de similitud, visualizaciones comparativas y un archivo JSON detallado, se guardarán en el directorio de salida especificado.

---

## 🔧 Solución de Errores Comunes

### Problemas al Guardar Archivos BibTeX

Durante el desarrollo, se encontraron y solucionaron dos errores comunes con la librería `bibtexparser`:

1.  **Error con el campo 'ID'**: La librería esperaba que los campos clave `ENTRYTYPE` e `ID` estuvieran en mayúsculas.
    * **Solución**: Se añadió código para renombrar automáticamente las columnas `entrytype` a `ENTRYTYPE` y `id` a `ID` antes de guardar el archivo.

2.  **Error con el tipo de datos**: La librería requiere que todos los valores de los campos sean *strings*, pero pandas a veces infería otros tipos de datos (como números).
    * **Solución**: Se implementó un paso para convertir explícitamente todos los valores de los campos a *strings* antes de la escritura, excluyendo los valores nulos (`None`).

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

# Requerimiento 3: Análisis de Frecuencia de Palabras en Abstracts

Para implementar el análisis de frecuencia de palabras en los abstracts y generar palabras asociadas, se crearon nuevos módulos en el proyecto. A continuación se detalla cada uno de los archivos y algoritmos.

---

### Pasos de la Implementación

1.  **Crear un módulo** para el análisis de frecuencia de palabras.
2.  **Implementar algoritmos** para la extracción de palabras clave.
3.  **Crear funciones** para la evaluación de precisión.
4.  **Desarrollar una interfaz** para visualizar los resultados.

---

## ⚙️ Explicación Detallada del Funcionamiento

### `WordFrequencyAnalyzer` class

#### 1. Preprocesamiento del Texto
* **Función**: `preprocess_text()`
* **Objetivo**: Preparar el texto para el análisis, eliminando ruido y normalizando las palabras.
* **Algoritmo**:
    * Convertir todo a minúsculas para uniformidad.
    * Eliminar caracteres no alfabéticos (números, puntuación).
    * Tokenizar el texto en palabras individuales.
    * Eliminar *stopwords* (palabras comunes como "the", "a", etc.).
    * Lematizar las palabras para convertirlas a su forma base (e.g., "running" -> "run").

#### 2. Cálculo de Frecuencia de Palabras de Categoría
* **Función**: `find_frequency_for_category()`
* **Objetivo**: Contar cuántas veces aparecen las palabras de interés en los abstracts.
* **Algoritmo**:
    * Preprocesar las palabras de la categoría de interés.
    * Para cada abstract, buscar ocurrencias de cada palabra de la categoría.
    * Contar las frecuencias usando expresiones regulares para asegurar que se encuentran palabras completas.

#### 3. Extracción de Palabras Asociadas
* **Función**: `extract_associated_words()`
* **Objetivo**: Encontrar palabras relacionadas con la categoría usando diferentes métodos.
* **Métodos Implementados**:
    * **a) TF-IDF (Term Frequency-Inverse Document Frequency)**
        * **Funcionamiento**: Pondera las palabras según su frecuencia en el documento y su rareza en todo el corpus. Las palabras con mayor puntuación TF-IDF se consideran más relevantes.
        * **Fortalezas**: Identifica palabras que son distintivas de un documento en el contexto del corpus.
    * **b) Análisis de Bigramas**
        * **Funcionamiento**: Encuentra pares de palabras que aparecen juntas con frecuencia significativa utilizando la métrica PMI (Pointwise Mutual Information) para medir la asociación.
        * **Fortalezas**: Identifica palabras que co-ocurren contextualmente con los términos de interés.
    * **c) Word Embeddings (Word2Vec)**
        * **Funcionamiento**: Utiliza un modelo pre-entrenado que representa palabras como vectores semánticos. Calcula la similitud del coseno entre cada palabra del corpus y las palabras de la categoría.
        * **Fortalezas**: Capta relaciones semánticas profundas, incluso si las palabras no aparecen juntas explícitamente.

### Interpretación de los Resultados de Similitud

A continuación se presenta una tabla comparativa de los tres métodos de análisis que muestra cómo interpretar los resultados y puntuaciones de cada uno:

| **Método** | **Puntuación** | **Rango de valores** | **Interpretación** | **Fortalezas** | **Ejemplo práctico** |
|------------|----------------|----------------------|-------------------|----------------|----------------------|
| **TF-IDF** | Puntuación TF-IDF | Positivo, sin límite superior definido (típicamente entre 0 y 10) | **Alto (ej: 0.8)**: Palabras distintivas y características del corpus<br>**Medio**: Palabras moderadamente importantes<br>**Bajo (cercano a 0)**: Palabras poco distintivas o muy comunes | • Identifica términos técnicos específicos<br>• Destaca palabras únicas del corpus<br>• Pondera según relevancia estadística | Si "transformer" tiene 0.85 y "model" tiene 0.25, significa que "transformer" es mucho más distintivo del tema específico analizado |
| **Bigramas (PMI)** | Pointwise Mutual Information | Teóricamente de -∞ a +∞<br>(en práctica de -2 a 10) | **Alto (>5)**: Asociación muy fuerte entre palabras<br>**Medio (2-5)**: Buena asociación<br>**Cercano a 0**: Asociación casual<br>**Negativo**: Palabras que evitan aparecer juntas | • Captura coocurrencias contextualmente relevantes<br>• Identifica palabras que aparecen juntas de manera no aleatoria<br>• Detecta frases y conceptos compuestos | Si "learning" tiene PMI de 6.2, significa que forma bigramas muy fuertes con palabras de la categoría (como "machine learning") |
| **Word2Vec** | Similitud coseno | -1 a 1<br>(en práctica de 0 a 1 para palabras relacionadas) | **Alto (>0.8)**: Muy semánticamente similares<br>**Medio (0.4-0.7)**: Relación semántica moderada<br>**Bajo (<0.3)**: Poca relación semántica | • Capta relaciones semánticas profundas<br>• Identifica sinónimos y conceptos relacionados<br>• Funciona incluso si las palabras no aparecen juntas | Si "neural" tiene similitud de 0.75, es semánticamente cercana a palabras de la categoría, aunque no aparezcan juntas en el texto |

#### ¿Cuál método elegir según el objetivo?

| **Si buscas...** | **Método recomendado** | **Razón** |
|-----------------|----------------------|----------|
| Términos técnicos específicos del corpus | TF-IDF | Identifica palabras características que destacan estadísticamente en tu conjunto específico de documentos |
| Palabras que aparecen en contextos similares | Bigramas (PMI) | Encuentra palabras que aparecen físicamente cerca de los términos de interés, útil para identificar terminología asociada |
| Conceptos semánticamente relacionados | Word2Vec | Descubre relaciones conceptuales más profundas, incluso cuando las palabras no aparecen juntas en el texto |
| Análisis exploratorio completo | Los tres métodos | Cada método ofrece una perspectiva complementaria, revelando diferentes tipos de asociaciones |

#### 4. Evaluación de Precisión
* **Función**: `evaluate_precision()`
* **Objetivo**: Determinar qué tan precisas son las palabras asociadas encontradas.
* **Métodos Implementados**:
    * **a) Evaluación basada en Word2Vec**
        * **Funcionamiento**: Calcula la similitud semántica promedio entre cada palabra asociada y las palabras de la categoría.
        * **Ventaja**: Considera el significado semántico en lugar de solo la coincidencia de texto.
    * **b) Evaluación basada en Jaccard (método de respaldo)**
        * **Funcionamiento**: Mide la superposición de caracteres entre las palabras asociadas y las de la categoría usando el coeficiente de Jaccard: `|A ∩ B| / |A ∪ B|`.
        * **Ventaja**: Es un método simple que no requiere modelos pre-entrenados.

---

## 📄 Explicación de los Archivos Generados

1.  **`word_frequency.py`**
    * Este es el núcleo de la implementación. Contiene la clase `WordFrequencyAnalyzer` con todos los algoritmos y funciones de visualización, diseñada para ser flexible y reutilizable.

2.  **`word_frequency_analyzer.py`**
    * Este script implementa el flujo de trabajo principal: carga los artículos, inicializa el analizador, calcula frecuencias, extrae palabras asociadas, evalúa la precisión y genera los resultados finales.

3.  **`run_word_frequency_analysis.py`**
    * Un script simple para ejecutar el análisis completo desde la línea de comandos, facilitando su uso sin necesidad de editar código.

---

## 📊 Resultados Generados

La herramienta genera varios archivos para ayudar a entender las relaciones entre palabras:

* **Archivo JSON con el análisis completo**:
    * Frecuencia de cada palabra de la categoría.
    * Palabras asociadas encontradas por cada método.
    * Puntuaciones de precisión de cada método.
    * Indicación del método con mejor desempeño.
* **Visualizaciones**:
    * Gráfico de barras de la frecuencia de palabras de la categoría.
    * Gráficos de las palabras asociadas encontradas por cada método.
    * Gráfico comparativo visual del rendimiento de los métodos.

---

## ▶️ Cómo Ejecutar el Análisis

Para analizar la frecuencia de palabras en los abstracts, sigue estos pasos:

1.  Asegúrate de tener todas las dependencias instaladas.

2.  Ejecuta el script desde la línea de comandos:
    ```bash
    python run_word_frequency_analysis.py
    ```

3.  Opcionalmente, puedes especificar un archivo CSV diferente:
    ```bash
    python run_word_frequency_analysis.py --file_path /ruta/a/tu/archivo.csv
    ```

4.  Revisa los resultados generados en el directorio de salida (por defecto: `word_frequency_results/`).

Este análisis proporciona información valiosa sobre la frecuencia de términos y descubre nuevas palabras asociadas que podrían no ser evidentes a simple vista.
# src/scraping/scrapers.py

import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

def setup_driver(download_dir: str) -> webdriver.Chrome:
    """Configura el driver de Chrome para descargas automáticas."""
    chrome_options = Options()
    # Preferencias para descargar archivos automáticamente en el directorio especificado
    prefs = {
        "download.default_directory": download_dir,
        "download.prompt_for_download": False,
        "download.directory_upgrade": True,
        "plugins.always_open_pdf_externally": True  # Evita que los PDFs se abran en el navegador
    }
    chrome_options.add_experimental_option("prefs", prefs)
    
    # Instala y configura el servicio de ChromeDriver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    return driver

def scrape_sciencedirect(query: str, download_dir: str):
    """
    Busca en ScienceDirect y descarga los resultados. Requiere login manual.
    NOTA: Los selectores de la página pueden cambiar y romper el script.
    """
    print(f"--- Iniciando scraping en ScienceDirect para la búsqueda: '{query}' ---")
    
    absolute_download_dir = os.path.abspath(download_dir)
    driver = setup_driver(absolute_download_dir)
    
    try:
        # 1. NAVEGACIÓN MANUAL PARA LOGIN
        # IMPORTANTE: Cambia esta URL por la que usas en el portal de tu biblioteca para acceder a ScienceDirect.
        login_url = "https://login.crai.referencistas.com/login?url=https://www.sciencedirect.com"
        driver.get(login_url)
        
        print("\n" + "="*60)
        print(" ACCIÓN REQUERIDA: Inicia sesión en ScienceDirect")
        print("="*60)
        print("1. En la ventana del navegador que se ha abierto, inicia sesión con tu cuenta institucional.")
        print("2. Una vez que el acceso esté validado (generalmente verás el logo de tu universidad),")
        input("   vuelve a esta terminal y presiona 'Enter' para continuar...")
        print("="*60 + "\n")

        print("Login detectado. Continuando con la automatización...")

        # 2. Realizar la búsqueda después del login
        driver.get(f"https://www.sciencedirect.com/search?qs={query.replace(' ', '%20')}")
        wait = WebDriverWait(driver, 20)

        # 3. Aceptar cookies si aparece el banner
        try:
            cookie_button = wait.until(EC.element_to_be_clickable((By.ID, "onetrust-accept-btn-handler")))
            cookie_button.click()
            print("Cookies aceptadas.")
        except Exception:
            print("No se encontró el banner de cookies o ya fue aceptado.")

        page_count = 1
        while True:
            print(f"\nProcesando página {page_count}...")
            
            try:
                wait.until(EC.presence_of_element_located((By.ID, "srp-results-list")))
                time.sleep(5)

                select_all_checkbox = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[data-testid='select-all-results-checkbox']")))
                driver.execute_script("arguments[0].click();", select_all_checkbox)
                print("Se seleccionaron todos los resultados de la página.")

                export_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-testid='export-button']")))
                export_button.click()
                print("Botón de exportar presionado.")

                bibtex_radio_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//label[contains(., 'Export citation to BibTeX')]")))
                bibtex_radio_button.click()
                
                download_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-testid='export-citations-button']")))
                download_button.click()
                print(f"Descarga iniciada para la página {page_count}. Esperando 10 segundos...")
                time.sleep(10)
            except Exception as e:
                print(f"Error al procesar la página {page_count}: {e}. Saltando a la siguiente.")

            try:
                next_button = driver.find_element(By.CSS_SELECTOR, "a[data-testid='next-page-link']:not([disabled])")
                print("Navegando a la siguiente página...")
                next_button.click()
                page_count += 1
            except Exception:
                print("No se encontró el botón 'Siguiente' o es la última página.")
                break
                
    except Exception as e:
        print(f"Ocurrió un error inesperado durante el scraping de ScienceDirect: {e}")
    finally:
        print("--- Scraping de ScienceDirect finalizado. ---")
        driver.quit()
\
def scrape_ieee(query: str, download_dir: str):
    """
    Busca en IEEE Xplore y descarga los resultados. Requiere login manual.
    NOTA: Los selectores de la página pueden cambiar y romper el script.
    """
    print(f"\n--- Iniciando scraping en IEEE Xplore para: '{query}' ---")
    absolute_download_dir = os.path.abspath(download_dir)
    driver = setup_driver(absolute_download_dir)

    try:
        # 1. NAVEGACIÓN MANUAL PARA LOGIN
        # IMPORTANTE: Cambia esta URL por la que usas en el portal de tu biblioteca para acceder a IEEE.
        login_url = "https://ieeexplore-ieee-org.crai.referencistas.com/Xplore/home.jsp"
        driver.get(login_url)

        print("\n" + "="*60)
        print(" ACCIÓN REQUERIDA: Inicia sesión en IEEE Xplore")
        print("="*60)
        print("1. En la ventana del navegador, usa 'Institutional Sign In' o el método que corresponda.")
        print("2. Una vez que el acceso esté validado (verás el logo de tu institución),")
        input("   vuelve a esta terminal y presiona 'Enter' para continuar...")
        print("="*60 + "\n")

        print("Login detectado. Continuando con la automatización...")

        # 2. Realizar la búsqueda después del login
        # El formato de la URL de búsqueda de IEEE es un poco diferente
        search_url = f"https://ieeexplore.ieee.org/search/searchresult.jsp?newsearch=true&queryText={query.replace(' ', '%20')}"
        driver.get(search_url)
        wait = WebDriverWait(driver, 30)

        page_count = 1
        while True:
            print(f"\nProcesando página {page_count} de IEEE...")
            
            try:
                # Esperar a que los resultados carguen
                wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div.List-results-container")))
                time.sleep(5) # Pausa para asegurar que todo el JS se ejecute

                # 3. Seleccionar todos los resultados en la página
                select_all_checkbox = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "xpl-select-all-on-page input")))
                select_all_checkbox.click() # Usamos .click() directamente, es más fiable para checkboxes
                print("Se seleccionaron todos los resultados de la página.")
                time.sleep(2)

                # 4. Abrir el menú de exportación
                export_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "xpl-export-button button")))
                export_button.click()
                print("Botón de exportar presionado.")

                # 5. Seleccionar 'Citations' y 'BibTeX' en el modal
                export_modal_citations = wait.until(EC.element_to_be_clickable((By.XPATH, "//xpl-export-modal//label[contains(., 'Citations')]")))
                export_modal_citations.click()
                
                export_modal_bibtex = wait.until(EC.element_to_be_clickable((By.XPATH, "//xpl-export-modal//label[contains(., 'BibTeX')]")))
                export_modal_bibtex.click()
                print("Formato de exportación seleccionado: Citations, BibTeX.")

                # 6. Iniciar la descarga
                download_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "xpl-export-modal .export-button")))
                download_button.click()
                print(f"Descarga iniciada para la página {page_count}. Esperando 15 segundos...")
                time.sleep(15) # IEEE puede tardar un poco más en generar y descargar el archivo

            except Exception as e:
                print(f"Error al procesar la página {page_count} de IEEE: {e}. Saltando a la siguiente.")

            # 7. Ir a la siguiente página
            try:
                # El botón de siguiente es un <a> con la clase 'next-btn'
                next_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a.next-btn:not(.disabled)")))
                next_button.click()
                page_count += 1
            except Exception:
                print("No se encontró el botón 'Siguiente' o es la última página. Finalizando scraping de IEEE.")
                break
                
    except Exception as e:
        print(f"Ocurrió un error inesperado durante el scraping de IEEE: {e}")
    finally:
        print("--- Scraping de IEEE Xplore finalizado. ---")
        driver.quit()
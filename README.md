# World Population Map Project

Este proyecto utiliza técnicas de web scraping para obtener información sobre la población mundial y las coordenadas geográficas de las capitales de cada país. Los datos obtenidos se procesan y se fusionan para finalmente ser visualizados en un mapa interactivo utilizando Folium.

## Estructura del Proyecto

La estructura del proyecto está diseñada para ser modular, escalable y fácil de mantener. El código se divide en varios módulos dentro del directorio src/, cada uno encargado de una parte específica del flujo de trabajo.

```bash
    world-population/
    │
    ├── data/
    │   ├── population_by_country.csv                           # Archivo CSV generado con los datos de población
    │   ├── geographic_coordinates_by_country.csv               # Archivo CSV generado con las coordenadas geográficas
    │   ├── population_by_Country_Capital_coordinates.csv       # Archivo CSV con la fusión de los dos datasets
    │   └── world_population_map.html                           # Archivo html donde se guarda el mapa generado
    │
    ├── notebooks/
    │   └── world_population.ipynb      # Jupyter Notebook que contiene el código de todo el proyecto
    │
    ├── src/
    │   ├── scraping.py                 # Código Python para realizar el web scraping
    │   ├── data_processing.py          # Funciones para procesar los datos antes de hacer el merge
    │   └── map_generation.py           # Código para generar el mapa con folium
    │
    ├── .gitignore                      # Para ignorar archivos y carpetas como venv/ y otros temporales
    ├── requirements.txt                # Archivo con las dependencias del proyecto
    ├── README.md                       # Documento con la descripción del proyecto
    ├── LICENSE                         # Licencia Apache v2
    └── 
```

## Flujo de Trabajo

El flujo de trabajo del proyecto está dividido en tres etapas principales: Scraping, Procesamiento de Datos, y Generación del Mapa.

### 1. Web Scraping

El archivo scraping se encarga de obtener los datos de la población de los países y sus coordenadas geográficas de dos fuentes web diferentes.

* get_population_data(): Obtiene los datos de población de cada país desde [Worldometers](https://www.worldometers.info/world-population/population-by-country/).
* get_geographic_coordinates(): Obtiene las coordenadas geográficas (latitud y longitud) de las capitales desde [Gist](https://gist.github.com/ofou/df09a6834a8421b4f376c875194915c9).

### 2. Procesamiento de Datos

El archivo data_processing.py contiene la función clean_and_merge() que:

* Limpia y homologa los nombres de los países para asegurar que los datos de ambas fuentes coincidan correctamente.
* Fusiona los datos de población y coordenadas geográficas en un solo DataFrame.

### 3. Generación del Mapa

En map_generation.py, se encuentra la función generate_population_map() que utiliza Folium para generar un mapa interactivo con las siguientes características:

* Marcadores de países: Para cada país, se coloca un marcador en la ubicación de su capital.
* Popups con información: Al hacer clic en un marcador, se muestra información relevante del país como el nombre, la población y el rango en el mundo.
* Cluster de marcadores: Los marcadores están agrupados usando MarkerCluster para mejorar la visualización.

### 4. Uso en Jupyter Notebook

En el Jupyter Notebook world_population.ipynb, se puede observar cómo se integran todas las funciones en el flujo de trabajo. A continuación se muestra el código básico para ejecutar el proyecto:

```bash
    from src.scraping import get_population_data, get_geographic_coordinates
    from src.data_processing import clean_and_merge
    from src.map_generation import generate_population_map

    # get data about population by country
    population_data = get_population_data()
    if population_data is not None:
        population_data.to_csv('data/population_by_country.csv', index=False)
    else:
        print("Population data is None")

    # get data about capital latitude and longitude by country 
    geographic_coordinates_data = get_geographic_coordinates()
    if geographic_coordinates_data is not None:
        geographic_coordinates_data.to_csv('data/geographic_coordinates_by_country.csv', index=False)
    else:
        print("Geographic coordinates data is None")

    if (population_data is not None and geographic_coordinates_data is not None):
        # Process and merge data
        merged_data = clean_and_merge(population_data, geographic_coordinates_data)
        
        if merged_data is not None:
            merged_data.to_csv('data/population_by_Country_Capital_coordinates.csv', index=False)            
            # Generate map
            population_map = generate_population_map(merged_data)
            # show map
            display(population_map)            
            # save map
            population_map.save("data/world_population_map.html")
        else:
            print("Error, Merged data is None")            
    else:
        print("Error, Population data or Geographic coordinates data have problems")
        
```

### 5. Archivos Generados

Después de ejecutar el flujo de trabajo, se genera un archivo CSV llamado population_by_Country_Capital_coordinates.csv en la carpeta data/ que contiene la información fusionada de población y coordenadas geográficas.

Además, el mapa interactivo generado puede ser visualizado directamente en el Jupyter Notebook y se genera un archivo html con el en la carpeta data/.

## Dependencias

Este proyecto requiere las siguientes dependencias:

* requests: Para realizar peticiones HTTP y obtener los datos de las páginas web.
* beautifulsoup4: Para parsear el HTML y extraer los datos relevantes.
* pandas: Para manipular y procesar los datos obtenidos.
* folium: Para generar mapas interactivos.
* html5lib: Dependencia para BeautifulSoup.
* Jupyter Notebook: Para ejecutar y visualizar el flujo de trabajo interactivo.

Todas las dependencias están listadas en el archivo requirements.txt y se pueden instalar usando:

```bash
    pip install -r requirements.txt
```

## Configuración de VSCode para trabajar con Jupyter Notebooks

Si estás trabajando en este proyecto en VSCode y encuentras problemas con las rutas al ejecutar el Jupyter Notebook (por ejemplo, world_population.ipynb importando desde src), especialmente cuando se encuentran en subcarpetas, una solución para el problema es configurar la raíz del cuaderno en la carpeta raíz del proyecto.

### Solución:

Para solucionar el problema de rutas relativas, sigue estos pasos:

1. Abre la carpeta del proyecto en VSCode.
2. Asegúrate de que tu Jupyter Notebook esté ubicado en la carpeta notebooks/ (o cualquier otra subcarpeta en la que estés trabajando).
3. En el archivo de configuración de VSCode (settings.json), agrega lo siguiente:

```bash
{
    "jupyter.notebookFileRoot": "${workspaceFolder}"
}
```

Esto asegura que la carpeta raíz del proyecto sea utilizada como la raíz para resolver las rutas en el Jupyter Notebook. Como resultado, las importaciones y las rutas a archivos (como los que están en src/ o data/) deberían resolverse correctamente.

### ¿Por qué es necesario este ajuste?

Cuando trabajas con Jupyter Notebooks dentro de subcarpetas (como notebooks/), VSCode de forma predeterminada no sabe cómo resolver correctamente las rutas relativas para los archivos fuera de esa subcarpeta. Al configurar jupyter.notebookFileRoot a ${workspaceFolder}, le indicamos a VSCode que use la carpeta raíz del proyecto como base para las rutas dentro del Notebook.
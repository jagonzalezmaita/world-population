import requests
from bs4 import BeautifulSoup
import pandas as pd

def get_population_data():
    # We Download the info of the web page:
    url_population = 'https://www.worldometers.info/world-population/population-by-country/'    
    # We use get to download the contents of the webpage in text format and store in a variable page
    try:
        page_population = requests.get(url_population).text
    except requests.exceptions.RequestException as e:
        print(f"Error en la solicitud: {e}")    
    # create a soup object using the variable 'page_population'
    soup_population = BeautifulSoup(page_population,"html.parser")
    #print(soup_population)
    
    # find a html table in the web page. In html table is represented by the tag <table>
    tables_population = soup_population.find_all ('table')
    ## we can see how many tables were found by checking the length of the tables list
    len(tables_population)    
    # We get the information table.
    table_population = soup_population.find_all ('table')[0]
    #print(table_population)
    
    # We get the titles
    titles_population =table_population.find_all ('th')
    #print(titles_population)    
    # Clean Titles
    table_titles_population = [title.text.strip() for title in titles_population]
    #print(table_titles_population)
    
    # We create a dataframe with pandas
    population_data = pd.DataFrame(columns=table_titles_population)
    #print(population_data)    
    # Rename "#" to "Rank" and "Country (or dependency)" to "Country"
    population_data = population_data.rename(columns={'#': 'Rank', "Country (or dependency)":"Country"})
    #print(population_data)
    
    # We load the data, row by row
    for row in table_population.tbody.find_all("tr"):
        col = row.find_all("td")
        if (col != []):
            population_data.loc[len(population_data)] = ({'Rank': col[0].text,
                                                            'Country':col[1].text,
                                                            'Population (2024)':col[2].text,
                                                            'Yearly Change':col[3].text,
                                                            'Net Change':col[4].text,
                                                            'Density (P/Km²)':col[5].text,
                                                            'Land Area (Km²)':col[6].text,
                                                            'Migrants (net)':col[7].text,
                                                            'Fert. Rate':col[8].text,
                                                            'Med. Age':col[9].text,
                                                            'Urban Pop %':col[10].text,
                                                            'World Share':col[11].text
                                                        })
    
    return population_data

def get_geographic_coordinates():
    # We Download the info of the web page:
    url_geographic_coordinates = "https://gist.github.com/ofou/df09a6834a8421b4f376c875194915c9#file-country-capital-lat-long-population-csv"
    # We use get to download the contents of the webpage in text format and store in a variable page
    try:
        page_geographic_coordinates = requests.get(url_geographic_coordinates).text
    except requests.exceptions.RequestException as e:
        print(f"Error en la solicitud: {e}")
    # create a soup object using the variable 'page_geographic_coordinates'
    soup_geographic_coordinates = BeautifulSoup(page_geographic_coordinates,"html.parser")
    #print(soup_geographic_coordinates)
    
    # find a html table in the web page. In html table is represented by the tag <table>
    tables_geographic_coordinates = soup_geographic_coordinates.find_all ('table')
    # we can see how many tables were found by checking the length of the tables list
    len(tables_geographic_coordinates)
    # We get the information table.
    table_geographic_coordinates = soup_geographic_coordinates.find_all ('table')[0]
    #print(table_geographic_coordinates)
    
    # We get the titles
    titles_geographic_coordinates =table_geographic_coordinates.find_all ('th')
    #print(titles_geographic_coordinates)
    # Clean Titles
    table_titles_geographic_coordinates = [title.text.strip() for title in titles_geographic_coordinates]
    #print(table_titles_geographic_coordinates)
    
    # We create a dataframe with pandas
    geographic_coordinates_data = pd.DataFrame(columns=table_titles_geographic_coordinates)
    #print(geographic_coordinates_data)
    # Delete columns 'Population' and 'Capital Type'
    geographic_coordinates_data = geographic_coordinates_data.drop(['Population', 'Capital Type'], axis=1)
    # Rename 'Capital City' to 'Capital'
    geographic_coordinates_data = geographic_coordinates_data.rename(columns={'Capital City': 'Capital'})
    #print(geographic_coordinates_data)
    
    # We load the data, row by row
    for row in table_geographic_coordinates.tbody.find_all("tr"):
        col = row.find_all("td")
        if (col != []):
            geographic_coordinates_data.loc[len(geographic_coordinates_data)] = ({'Country': col[1].text,
                                                                                    'Capital':col[2].text,
                                                                                    'Latitude':col[3].text,
                                                                                    'Longitude':col[4].text,
                                                                                })

    return geographic_coordinates_data

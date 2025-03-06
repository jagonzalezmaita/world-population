import pandas as pd
import folium
from folium.plugins import MarkerCluster
## Import folium DivIcon plugin
#from folium.features import DivIcon

def generate_population_map(data):
    # Initial the map
    population_world_map = folium.Map(
                                        location=[0.224472, -24.413472], 
                                        zoom_start=1, 
                                        tiles='cartodb positron',
                                    ) 

    # create a new vector layer on top of your world map using the GeoJSON provided at the given URL.
    political_countries_url = "http://geojson.xyz/naturalearth-3.3.0/ne_50m_admin_0_countries.geojson"
    folium.GeoJson(political_countries_url).add_to(population_world_map)

    # Allows you to group markers on a map. This is useful for simplifying maps with many markers.
    marker_cluster = MarkerCluster()
    # Add marker_cluster to current site_map
    population_world_map.add_child(marker_cluster)

    # for each row in data (is a dataframe) create a Marker object and customize the Marker's icon property
    for index,row in data.iterrows():
        if not pd.isnull(row['Capital']):
            country = row['Country']
            capital = row['Capital']
            latitude = row['Latitude']
            longitude = row['Longitude']
            rank = row['Rank']
            population = row['Population (2024)']
            # yearly_change = row ['Yearly Change']
            # net_change = row ['Net Change']
            # density = row['Density (P/Km²)']
            # area = row['Land Area (Km²)']
            # migrants = row['Migrants (net)']
            # fert_rate = row['Fert. Rate']
            # med_age = row['Med. Age']
            # urban_pop = row['Urban Pop %']
            # world_share = row['World Share']
            
            html_popup=f'''<div style="font-size: 12; 
                                    color:#0306D3;">
                            <b>{country}</b><br>
                            Capital: {capital}<br>
                            Rank: {rank} <br>
                            Population: {population}
                        </div>'''
            ## to add circles to a map. The radius is measured in meters, will have a fixed position on the map.
            # circle = folium.Circle(location = [latitude, longitude], 
            #                         radius=1000, 
            #                         color='lightgreen', 
            #                         fill=True).add_child(folium.Popup(html_popup, max_width="100%"))
            
            # has a specific radius in pixels, it does not change size on the screen when zoomed.
            marker = folium.map.Marker(
                location = [latitude, longitude],
                popup=html_popup,
                tooltip='<strong>Click here to see Popup</strong>',
                ## Create an icon as a text label
                # icon=DivIcon(                
                #     icon_size=(20,20),
                #     icon_anchor=(0,0),
                #     html=capital,
                #     ),            
                icon=folium.Icon(color='green',
                                    icon_color='white',
                                    icon='info',
                                    prefix='fa')
                )
            #population_world_map.add_child(circle)
            marker_cluster.add_child(marker)    
    
    return population_world_map
import pandas as pd

def clean_and_merge(population_data, geographic_coordinates_data):
    population_confict_list = ["United States",
                            "Russia",
                            "DR Congo",
                            "Vietnam",
                            "Iran",
                            "Tanzania",
                            "South Korea",
                            "Venezuela",
                            "North Korea",
                            "Syria",
                            "Taiwan",
                            "Bolivia",
                            "Czech Republic (Czechia)",
                            "Laos",
                            "Hong Kong",
                            "Moldova",
                            "North Macedonia",
                            "Eswatini",
                            "Macao",
                            "Micronesia",
                            "Brunei ",
                            "Sao Tome & Principe",
                            "St. Vincent & Grenadines",
                            "U.S. Virgin Islands",
                            "Saint Kitts & Nevis",
                            "Turks and Caicos",
                            "Sint Maarten",
                            "Wallis & Futuna",
                            "Saint Pierre & Miquelon",
                            "Falkland Islands"
                            ]
    
    geographic_coordinates_confict_list = ["United States of America",
                                            "Russian Federation",
                                            "Democratic Republic of the Congo",
                                            "Viet Nam",
                                            "Iran (Islamic Republic of)",
                                            "United Republic of Tanzania",
                                            "Republic of Korea",
                                            "Venezuela (Bolivarian Republic of)",
                                            "Dem. People's Republic of Korea",
                                            "Syrian Arab Republic",
                                            "China, Taiwan Province of China",
                                            "Bolivia (Plurinational State of)",
                                            "Czechia",
                                            "Lao People's Democratic Republic",
                                            "China, Hong Kong SAR",
                                            "Republic of Moldova",
                                            "TFYR Macedonia",
                                            "Swaziland",
                                            "China, Macao SAR",
                                            "Micronesia (Fed. States of)",
                                            "Brunei Darussalam",
                                            "Sao Tome and Principe",
                                            "Saint Vincent and the Grenadines",
                                            "United States Virgin Islands",
                                            "Saint Kitts and Nevis",
                                            "Turks and Caicos Islands",
                                            "Sint Maarten (Dutch part)",
                                            "Wallis and Futuna Islands",
                                            "Saint Pierre and Miquelon",
                                            "Falkland Islands (Malvinas)"
                                            ]
    
    # We reemplace Countries names in confict
    for i in range(0,len(geographic_coordinates_confict_list)):
        geographic_coordinates_data['Country']=geographic_coordinates_data['Country'].replace(geographic_coordinates_confict_list[i], 
                                                                                                population_confict_list[i])
        
    # we make a left join merge
    merged_data=pd.merge(population_data, geographic_coordinates_data, how="left", on="Country")

    return merged_data
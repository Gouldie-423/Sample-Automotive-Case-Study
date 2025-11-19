import pandas as pd
import numpy as np
import scipy
import matplotlib.pyplot as plt
import os

output = []

directory_path = "FARS DATA"  # Replace with your directory
years = [i for i in range(2010,2024)]

for year in years:
    print(year)
    for item in os.listdir(directory_path+'/'+str(year)):
        if item == 'VEHICLE.CSV':
            vehicle = pd.read_csv(directory_path+'/'+str(year)+'/'+item,encoding='latin1')
        if item == 'vpicdecode.csv':
            vpic = pd.read_csv(directory_path+'/'+str(year)+'/'+item,encoding='latin1')

    #remove columns in both
    vehicle_data= vehicle[['STATE','ST_CASE','DAY','MONTH','OWNER','MAKE','MODEL','MAK_MOD','BODY_TYP','MOD_YEAR','DR_ZIP','FIRST_YR','LAST_YR']]
    vehicle_data['YEAR'] = year

    del vehicle

    vpic.columns = vpic.columns.str.upper()

    
    # Merge crash-specific VPIC rows into vehicle_data
    vehicle_data = pd.merge(
        vehicle_data,
        vpic[['STATE', 'ST_CASE','STATENAME', 'MAKE', 'MODEL', 'VEHICLETYPE']],  # take only needed fields
        on=['STATE', 'ST_CASE'],
        how='left'
    )
     #append to datastructure
    output.append(vehicle_data)
#concatenate dataframes into single file
output = pd.concat(output,axis=0)

output.to_csv('FARSData.csv')
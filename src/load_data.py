import pandasdmx as sdmx
import pandas as pd

ecb = sdmx.Request('ECB')

# Récupération des données (toutes les dates)
response = ecb.data(resource_id='IR_MRR_M', key={'CL_INDIC_IR_MRR_M': 'M.MRR.EUR.000'})

# Conversion en DataFrame
data = response.to_pandas()
data = data.rename(columns={'OBS_VALUE': 'bce_rate'})

# Filtrage des dates
data.index = pd.to_datetime(data.index)
data = data.loc['2015-01-01':'2025-01-01']

print(data.head())

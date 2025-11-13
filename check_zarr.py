import xarray as xr

# Charger le fichier Zarr
ds = xr.open_zarr("data.zarr")  # adapte le chemin si besoin

# Variables disponibles
print("=== Variables disponibles ===")
print(list(ds.data_vars.keys()))

# Dimensions
print("\n=== Dimensions ===")
print(ds.dims)

# Coordonnées
print("\n=== Temps ===")
print(ds['time'])
print("\n=== Latitude ===")
print(ds['latitude'])
print("\n=== Longitude ===")
print(ds['longitude'])

# Affichage complet du dataset
print("\n=== Résumé complet ===")
print(ds)

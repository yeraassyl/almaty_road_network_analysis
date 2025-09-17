import osmnx as ox

def download_road_network(north: float, south: float, east: float, west: float, network_type: str, filename: str):
    # Define the bounding box
    bbox = north, south, east, west
    
    # Download the road network graph within the specified bounding box
    G = ox.graph_from_bbox(bbox=bbox, network_type=network_type)
    
    # Save the graph to a GeoPackage file
    ox.save_graph_geopackage(G, filename)

def main():
    
    ox.settings.max_query_area_size=50000000000
    ox.settings.log_console=True

    south = 43.140845
    west = 76.740398
    north = 43.362398
    east = 77.118053


    download_road_network(north=north,south=south,east=east,west=west, network_type='drive', filename='almaty.gpkg')

def download_road_network(north: float, south: float, east: float, west: float, network_type: str):
    # Define the bounding box
    bbox = north, south, east, west
    
    # Download the road network graph within the specified bounding box
    return ox.graph_from_bbox(bbox=bbox, network_type=network_type)


south = 43.140845
west = 76.740398
north = 43.362398
east = 77.118053

G = download_road_network(north=north,south=south,east=east,west=west, network_type='drive')

if __name__ == '__main__':
    main()
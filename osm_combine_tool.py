def osm_combine(osm_feats):
    
    combine_feats= gpd.GeoDataFrame(pd.concat(osm_feats, ignore_index=True))

    return combine_feats



if __name__ == "__main__": 
    import geopandas as gpd 
    import pandas as pd
    from pathlib import Path
    import numpy
    from tqdm import tqdm
    from time import sleep
    import osm_only_polys as op
       
    reservoir = Path(r"\\172.16.20.69\Projects1\GGS\Source_Data\Vector\OSM\DO1\WestRussia\WestRussia-latest_osm_reservoirs_extract_osmium.geojson")
    waterway = Path(r"\\172.16.20.69\Projects1\GGS\Source_Data\Vector\OSM\DO1\WestRussia\WestRussia-latest_osm_waterways_extract_osmium.geojson")
    outdir =r"\\172.16.20.69\Projects1\GGS\Source_Data\Vector\OSM\DO1\WestRussia\combined"
    
    outpath = Path(outdir)
    
    outpath.mkdir(parents=True, exist_ok=True)
    
    fn = 'WestRussia_riverbanks_4'
    fileExt = '.geojson'

    
    reserv_gdf = gpd.read_file(reservoir)
    wtrway_gdf = gpd.read_file(waterway)
    

    
    reserv_poly = op.only_polys(reserv_gdf)
    wtrway_poly = op.only_polys(wtrway_gdf)
    
    feats = [reserv_poly,wtrway_poly]
    
    
    all_feats = osm_combine(feats)
    
        
    for index, row in tqdm (all_feats.iterrows(), total=all_feats.shape[0],
                   desc="Loading...",
                   ):
 
        sleep(0)
    


    all_feats.to_file(outpath.joinpath(fn + fileExt), driver = "GeoJSON") 
    
    print("file ", outpath.joinpath(fn + fileExt, " completed."))   
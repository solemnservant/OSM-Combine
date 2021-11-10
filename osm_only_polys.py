def only_polys(gdf):
    
    gdf['geom_type'] = gdf.geom_type

    #Finds features that are equal or below the designated criteria
    points = gdf[gdf['geom_type'] == 'Point'].index
    mlStr = gdf[gdf['geom_type'] == 'MultiLineString'].index
    lStr = gdf[gdf['geom_type'] == 'LineString'].index

    #Removes features that meets criteria from the geodataframe
    gdf.drop(points, inplace = True)
    gdf.drop(lStr, inplace=True)
    gdf.drop(mlStr, inplace=True)
        
    return gdf
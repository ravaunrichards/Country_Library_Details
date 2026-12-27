# Media and 3D Asset Library

Store asset metadata first. Store binaries only when rights and repository size permit. For large rasters, photogrammetry, point clouds, textures and 3D meshes, prefer documented external object storage or data-provider downloads rather than committing huge files.

Suggested asset folders:
- `2D/Flags/`, `2D/Maps/`, `2D/Documentary_Photos/`, `2D/Diagrams/`
- `3D/Terrain/`, `3D/Buildings/`, `3D/Plants/`, `3D/Animals/`, `3D/Objects/`
- `Textures/`, `Point_Clouds/`, `Elevation_Models/`, `Metadata/`

Supported formats should be documented per dataset: GeoJSON, GeoTIFF, GPKG, KML/KMZ (subject to source terms), glTF/GLB, OBJ, FBX, USD/USDZ, STL, PLY and common image/audio/video formats. Record CRS, units, scale and provenance where relevant.

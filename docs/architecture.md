# Repository Architecture & Naming Conventions

## Naming Principles
1. **Semantic Study Slugs (Journal-Independent):** Manuscripts, Python modules, result folders, and reviews use identical topic-based `snake_case` slugs so pivoting journals never breaks folder names or pipelines:
   - `surface_water_synthesis` (*target: Environmental Pollution*)
   - `systematic_evidence_map` (*target: Environmental Research*)
   - `geospatial_data_descriptor` (*target: Data in Brief*)
   - `sediment_spatial_ml` (*target: Journal of Hazardous Materials*)
2. **Zero Internal Symlinks:** Every path in `src/`, `docs/`, `literature/`, and `manuscripts/` resolves directly without symlink indirection.
3. **No Append-Only `_updated` / `_2` Versioning:** Git history tracks versions; superseded plans, legacy patches, and retired manuscripts live strictly in `archive/`.
4. **One Entrypoint:** Common operations run through `Makefile` (`make db`, `make studies`, `make pdfs`, `make bundles`, `make test`, `make all`).

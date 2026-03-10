import ee

# 1. Initialize Earth Engine with your true Project ID
ee.Initialize(project='galvanic-veld-489815-a8') 

# 2. Location: Coimbatore (Target Area)
point = ee.Geometry.Point([76.9558, 11.0168])

# 3. Fetch NDVI Data (Outcome 1 Foundation)
ndvi = ee.ImageCollection("MODIS/061/MOD13Q1") \
    .filterBounds(point) \
    .filterDate('2023-01-01', '2023-12-31') \
    .first()

print("✅ Satellite Data Pipeline: ACTIVE")
print(f"Verified NDVI Image ID: {ndvi.getInfo()['id']}")
print("Ready for Review 1: Macro-level data fetching operational.")
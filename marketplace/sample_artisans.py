# Demo data only: used when no real artisan is registered for a craft.
# Product types must match PRODUCT_TYPES in BuyerDashboard.jsx.
_PRODUCT_TYPES = ['Oil painting', 'Acrylic painting', 'Watercolor painting', 'Pastel art', 'Finger painting', 'Graphite sketching', 'Charcoal drawing', 'Zentangle art', 'Hand-carved sculpture', 'Clay pottery', 'Hand embroidery', 'Handloom weaving', 'Madhubani painting', 'Warli art', 'Gond art']

# name, lat, lng, units per week, rating
_PEOPLE = [
    ("Demo Artisan A (Bhubaneswar)", 20.2961, 85.8245, 40, 4.6),
    ("Demo Artisan B (Cuttack)", 20.4625, 85.8830, 30, 4.2),
    ("Demo Artisan C (Puri)", 19.8135, 85.8312, 25, 4.8),
    ("Demo Artisan D (Sambalpur)", 21.4669, 83.9812, 20, 4.0),
    ("Demo Artisan E (Berhampur)", 19.3150, 84.7941, 15, 4.5),
]

SAMPLE_ARTISANS = [
    {"id": f"demo-{t}-{p}", "name": name, "productType": product_type,
     "location": {"lat": lat, "lng": lng}, "capacityPerWeek": cap, "rating": rating}
    for t, product_type in enumerate(_PRODUCT_TYPES)
    for p, (name, lat, lng, cap, rating) in enumerate(_PEOPLE)
]
def calculate_price_per_sqft(listing_tuple):
    listing_id = listing_tuple[0]
    neighborhood = listing_tuple[1]
    price = listing_tuple[2]
    area_in_sqft = listing_tuple[3]
    return price / area_in_sqft

def find_best_value_listing(listings):
    best_listing_id = None
    lowest_ppsf = float('inf')
    
    for listing in listings:
        listing_id = listing[0]
        neighborhood = listing[1]
        price = listing[2]
        area_in_sqft = listing[3]
        
        price_per_sqft = calculate_price_per_sqft(listing)
        if price_per_sqft < lowest_ppsf:
            lowest_ppsf = price_per_sqft
            best_listing_id = listing_id
        elif price_per_sqft == lowest_ppsf:
            best_listing_id = min(best_listing_id, listing_id)
            
    return best_listing_id

def get_listings_in_neighborhood(listings, neighborhood_name):
    neighborhood_listings = []
    for listing in listings:
        listing_id = listing[0]
        neighborhood = listing[1]
        if neighborhood == neighborhood_name:
            neighborhood_listings.append(listing_id)
    return sorted(neighborhood_listings)

def get_neighborhood_value_summary(listings):
    neighborhood_totals = {}
    for listing in listings:
        listing_id = listing[0]
        neighborhood = listing[1]
        price = listing[2]
        area_in_sqft = listing[3]
        
        if neighborhood not in neighborhood_totals:
            neighborhood_totals[neighborhood] = 0
        neighborhood_totals[neighborhood] += price
    
    summary_list = []
    for neighborhood_name in sorted(neighborhood_totals.keys()):
        summary_list.append((neighborhood_name, neighborhood_totals[neighborhood_name]))
    
    return summary_list

def analyze_listings(listings):
    best_value_listing_id = find_best_value_listing(listings)
    riverside_listings = get_listings_in_neighborhood(listings, 'Riverside')
    neighborhood_summary = get_neighborhood_value_summary(listings)
    return (best_value_listing_id, riverside_listings, neighborhood_summary)

listings = [
    ('L101', 'Downtown', 500000, 800),    
    ('L205', 'Riverside', 450000, 1000),   
    ('L102', 'Downtown', 750000, 1200),   
    ('L301', 'Northwood', 350000, 900),    
    ('L206', 'Riverside', 600000, 1250)    
]

result = analyze_listings(listings)
print(result)


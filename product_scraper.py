import requests
import time
import random
from bs4 import BeautifulSoup
import re

class ProductScraper:
    def __init__(self):
        # Simple list of user agents instead of using fake-useragent
        self.user_agents = [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:89.0) Gecko/20100101 Firefox/89.0',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.1.1 Safari/605.1.15',
            'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        ]
        
        # Updated to include popular Indian e-commerce sites
        self.sellers = {
            'flipkart': {
                'name': 'Flipkart',
                'base_url': 'https://www.flipkart.com',
                'search_url': 'https://www.flipkart.com/search',
                'enabled': True
            },
            'amazon_in': {
                'name': 'Amazon India',
                'base_url': 'https://www.amazon.in',
                'search_url': 'https://www.amazon.in/s',
                'enabled': True
            },
            'myntra': {
                'name': 'Myntra',
                'base_url': 'https://www.myntra.com',
                'search_url': 'https://www.myntra.com/search',
                'enabled': True
            },
            'snapdeal': {
                'name': 'Snapdeal',
                'base_url': 'https://www.snapdeal.com',
                'search_url': 'https://www.snapdeal.com/search',
                'enabled': True
            },
            'paytmmall': {
                'name': 'Paytm Mall',
                'base_url': 'https://paytmmall.com',
                'search_url': 'https://paytmmall.com/search',
                'enabled': True
            },
            'jiomart': {
                'name': 'JioMart',
                'base_url': 'https://www.jiomart.com',
                'search_url': 'https://www.jiomart.com/search',
                'enabled': True
            },
            'bigbasket': {
                'name': 'BigBasket',
                'base_url': 'https://www.bigbasket.com',
                'search_url': 'https://www.bigbasket.com/search',
                'enabled': True
            },
            'grofers': {
                'name': 'Grofers',
                'base_url': 'https://grofers.com',
                'search_url': 'https://grofers.com/search',
                'enabled': True
            }
        }
        
    def search_product(self, product_name):
        """Search for a product across all enabled sellers"""
        all_products = []
        
        for seller_id, seller_info in self.sellers.items():
            if seller_info['enabled']:
                try:
                    products = self._search_seller(seller_id, product_name)
                    all_products.extend(products)
                    time.sleep(random.uniform(0.5, 1.5))  # Be respectful to servers
                except Exception as e:
                    print(f"Error searching {seller_id}: {str(e)}")
                    continue
        
        # Sort by price (lowest first)
        all_products.sort(key=lambda x: x.get('price', float('inf')))
        
        return all_products
    
    def _search_seller(self, seller_id, product_name):
        """Search for products on a specific seller"""
        # For demo purposes, we'll generate mock data
        # In a real implementation, you would scrape actual websites
        
        mock_products = self._generate_mock_products(seller_id, product_name)
        return mock_products
    
    def _generate_mock_products(self, seller_id, product_name):
        """Generate mock product data for demonstration"""
        seller_name = self.sellers[seller_id]['name']
        
        # Generate 3-8 products per seller
        num_products = random.randint(3, 8)
        products = []
        
        # Indian price ranges (in INR)
        price_ranges = {
            'flipkart': (500, 50000),
            'amazon_in': (400, 45000),
            'myntra': (300, 15000),
            'snapdeal': (200, 30000),
            'paytmmall': (250, 40000),
            'jiomart': (100, 20000),
            'bigbasket': (50, 5000),
            'grofers': (80, 3000)
        }
        
        min_price, max_price = price_ranges.get(seller_id, (100, 10000))
        
        for i in range(num_products):
            # Generate realistic price variations in INR
            base_price = random.uniform(min_price, max_price)
            price_variation = random.uniform(0.8, 1.3)
            price = round(base_price * price_variation, 2)
            
            # Generate product variations with Indian context
            variations = [
                f"{product_name} - {random.choice(['Standard', 'Premium', 'Deluxe', 'Pro', 'Basic'])} Edition",
                f"{product_name} - {random.choice(['Black', 'White', 'Silver', 'Gold', 'Blue'])} Color",
                f"{product_name} - {random.choice(['Small', 'Medium', 'Large', 'XL'])} Size",
                f"{product_name} - {random.choice(['2023', '2024'])} Model",
                f"{product_name} - {random.choice(['Wireless', 'Bluetooth', 'Smart', 'Digital'])} Version",
                f"{product_name} - {random.choice(['Made in India', 'Imported', 'Local'])} Product"
            ]
            
            product = {
                'id': f"{seller_id}_{i}_{int(time.time())}",
                'name': random.choice(variations),
                'price': price,
                'original_price': round(price * random.uniform(1.1, 1.4), 2) if random.random() > 0.7 else price,
                'seller': seller_name,
                'seller_id': seller_id,
                'rating': round(random.uniform(3.0, 5.0), 1),
                'reviews_count': random.randint(10, 5000),
                'availability': random.choice(['In Stock', 'Limited Stock', 'Out of Stock', 'Available for Delivery']),
                'shipping': random.choice(['Free Delivery', '₹40 Delivery', '₹60 Delivery', 'Express Delivery']),
                'url': f"https://{seller_id}.com/product/{i}",
                'image_url': f"https://via.placeholder.com/200x200/cccccc/666666?text={product_name[:10]}",
                'description': f"High-quality {product_name.lower()} with excellent features and great value for money. Available across India.",
                'features': [
                    "Premium quality materials",
                    "1 year warranty",
                    "Fast delivery across India",
                    "Customer support",
                    "Easy returns",
                    "Cash on Delivery available"
                ]
            }
            
            # Add some products with discounts
            if random.random() > 0.6:
                product['discount_percent'] = random.randint(10, 60)
                product['is_on_sale'] = True
            else:
                product['is_on_sale'] = False
            
            products.append(product)
        
        return products
    
    def _extract_price(self, price_text):
        """Extract numeric price from text"""
        if not price_text:
            return None
        
        # Remove common price prefixes and extract numbers
        price_text = re.sub(r'[^\d.,]', '', price_text)
        
        try:
            # Handle different price formats
            if ',' in price_text:
                price_text = price_text.replace(',', '')
            
            return float(price_text)
        except ValueError:
            return None
    
    def _get_headers(self):
        """Get headers for web requests"""
        return {
            'User-Agent': random.choice(self.user_agents),
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-IN,en;q=0.9,hi;q=0.8',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        }

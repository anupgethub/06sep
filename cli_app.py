#!/usr/bin/env python3
"""
Command Line Interface for Product Price Comparison
A simple terminal-based version of the product comparison app
"""

import sys
import json
import time
from datetime import datetime
from product_scraper import ProductScraper
from product_comparator import ProductComparator

class ProductComparisonCLI:
    def __init__(self):
        self.scraper = ProductScraper()
        self.comparator = ProductComparator()
        self.search_history = []
        
    def print_banner(self):
        """Print application banner"""
        banner = """
╔══════════════════════════════════════════════════════════════╗
║                    PRODUCT PRICE COMPARISON                  ║
║                        Command Line App                      ║
╚══════════════════════════════════════════════════════════════╝
        """
        print(banner)
    
    def print_menu(self):
        """Print main menu options"""
        menu = """
📋 MAIN MENU:
1. 🔍 Search for products
2. 📊 Compare products
3. 📚 View search history
4. 💾 Export comparison data
5. 🚪 Exit

Enter your choice (1-5): """
        return input(menu)
    
    def search_products(self):
        """Search for products across sellers"""
        print("\n🔍 PRODUCT SEARCH")
        print("=" * 50)
        
        product_name = input("Enter product name to search: ").strip()
        
        if not product_name:
            print("❌ Product name cannot be empty!")
            return None
        
        print(f"\n🔎 Searching for '{product_name}' across multiple sellers...")
        print("⏳ Please wait...")
        
        try:
            products = self.scraper.search_product(product_name)
            
            if not products:
                print("❌ No products found!")
                return None
            
            # Save to search history
            search_entry = {
                'product_name': product_name,
                'timestamp': datetime.now().isoformat(),
                'results_count': len(products),
                'products': products[:5]  # Save first 5 results
            }
            self.search_history.append(search_entry)
            
            print(f"\n✅ Found {len(products)} products across {len(set(p['seller'] for p in products))} sellers!")
            
            return products
            
        except Exception as e:
            print(f"❌ Error during search: {str(e)}")
            return None
    
    def display_products(self, products):
        """Display products in a formatted table"""
        if not products:
            return
        
        print(f"\n📋 SEARCH RESULTS ({len(products)} products)")
        print("=" * 100)
        print(f"{'#':<3} {'Product Name':<40} {'Price':<10} {'Rating':<8} {'Seller':<15} {'Reviews':<10}")
        print("-" * 100)
        
        for i, product in enumerate(products, 1):
            name = product['name'][:37] + "..." if len(product['name']) > 40 else product['name']
            price = f"${product['price']}"
            rating = f"{product['rating']}★"
            seller = product['seller']
            reviews = f"{product['reviews_count']:,}"
            
            print(f"{i:<3} {name:<40} {price:<10} {rating:<8} {seller:<15} {reviews:<10}")
        
        print("-" * 100)
    
    def select_products_for_comparison(self, products):
        """Let user select products for comparison"""
        if not products:
            return []
        
        print(f"\n📊 PRODUCT COMPARISON")
        print("=" * 50)
        print("Select products to compare (enter numbers separated by commas, or 'all' for all products):")
        
        selection = input("Selection: ").strip().lower()
        
        if selection == 'all':
            return products
        
        try:
            indices = [int(x.strip()) - 1 for x in selection.split(',')]
            selected_products = [products[i] for i in indices if 0 <= i < len(products)]
            return selected_products
        except (ValueError, IndexError):
            print("❌ Invalid selection! Please enter valid numbers.")
            return []
    
    def compare_products(self, products):
        """Compare selected products"""
        if len(products) < 2:
            print("❌ Need at least 2 products to compare!")
            return
        
        print(f"\n📊 COMPARING {len(products)} PRODUCTS")
        print("=" * 60)
        
        try:
            comparison_data = self.comparator.compare_products(products)
            
            if not comparison_data:
                print("❌ Comparison failed!")
                return
            
            self.display_comparison_summary(comparison_data)
            self.display_recommendations(comparison_data)
            self.display_seller_analysis(comparison_data)
            
            return comparison_data
            
        except Exception as e:
            print(f"❌ Error during comparison: {str(e)}")
            return None
    
    def display_comparison_summary(self, comparison_data):
        """Display comparison summary"""
        summary = comparison_data['summary']
        
        print("\n📈 SUMMARY STATISTICS")
        print("-" * 40)
        print(f"Total Products: {summary['total_products']}")
        print(f"Price Range: ${summary['price_range']['min']:.2f} - ${summary['price_range']['max']:.2f}")
        print(f"Average Price: ${summary['price_range']['avg']:.2f}")
        print(f"Median Price: ${summary['price_range']['median']:.2f}")
        print(f"Number of Sellers: {summary['sellers_count']}")
        print(f"Products on Sale: {summary['products_on_sale']}")
    
    def display_recommendations(self, comparison_data):
        """Display product recommendations"""
        recommendations = comparison_data['recommendations']
        
        print(f"\n💡 RECOMMENDATIONS")
        print("-" * 40)
        
        for rec in recommendations:
            product = rec['product']
            print(f"\n🎯 {rec['title']}")
            print(f"   Reason: {rec['reason']}")
            print(f"   Product: {product['name']}")
            print(f"   Price: ${product['price']}")
            print(f"   Seller: {product['seller']}")
            print(f"   Rating: {product['rating']}★ ({product['reviews_count']} reviews)")
    
    def display_seller_analysis(self, comparison_data):
        """Display seller analysis"""
        seller_analysis = comparison_data['seller_analysis']
        
        print(f"\n🏪 SELLER ANALYSIS")
        print("-" * 40)
        
        for seller, stats in seller_analysis['sellers'].items():
            print(f"\n📦 {seller}")
            print(f"   Average Price: ${stats['avg_price']:.2f}")
            print(f"   Price Range: ${stats['min_price']:.2f} - ${stats['max_price']:.2f}")
            print(f"   Products: {stats['product_count']}")
            print(f"   Average Rating: {stats['avg_rating']:.1f}★")
            print(f"   Total Reviews: {stats['total_reviews']:,}")
    
    def view_search_history(self):
        """Display search history"""
        if not self.search_history:
            print("\n📚 No search history found!")
            return
        
        print(f"\n📚 SEARCH HISTORY ({len(self.search_history)} searches)")
        print("=" * 80)
        
        for i, search in enumerate(reversed(self.search_history), 1):
            timestamp = datetime.fromisoformat(search['timestamp'])
            formatted_time = timestamp.strftime("%Y-%m-%d %H:%M:%S")
            
            print(f"\n{i}. 🔍 {search['product_name']}")
            print(f"   📅 {formatted_time}")
            print(f"   📊 {search['results_count']} products found")
            
            if search['products']:
                print("   📋 Top results:")
                for j, product in enumerate(search['products'][:3], 1):
                    print(f"      {j}. {product['name'][:50]}... - ${product['price']} ({product['seller']})")
    
    def export_comparison_data(self, comparison_data):
        """Export comparison data to JSON file"""
        if not comparison_data:
            print("❌ No comparison data to export!")
            return
        
        filename = f"comparison_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        try:
            with open(filename, 'w') as f:
                json.dump(comparison_data, f, indent=2)
            print(f"✅ Comparison data exported to {filename}")
        except Exception as e:
            print(f"❌ Error exporting data: {str(e)}")
    
    def run(self):
        """Main application loop"""
        self.print_banner()
        
        current_products = None
        current_comparison = None
        
        while True:
            try:
                choice = self.print_menu()
                
                if choice == '1':
                    # Search for products
                    current_products = self.search_products()
                    if current_products:
                        self.display_products(current_products)
                
                elif choice == '2':
                    # Compare products
                    if not current_products:
                        print("❌ No products loaded! Please search for products first.")
                        continue
                    
                    selected_products = self.select_products_for_comparison(current_products)
                    if selected_products:
                        current_comparison = self.compare_products(selected_products)
                
                elif choice == '3':
                    # View search history
                    self.view_search_history()
                
                elif choice == '4':
                    # Export comparison data
                    if current_comparison:
                        self.export_comparison_data(current_comparison)
                    else:
                        print("❌ No comparison data to export! Please compare products first.")
                
                elif choice == '5':
                    # Exit
                    print("\n👋 Thank you for using Product Price Comparison!")
                    print("Goodbye! 👋")
                    break
                
                else:
                    print("❌ Invalid choice! Please enter a number between 1-5.")
                
                if choice != '5':
                    input("\nPress Enter to continue...")
                    print("\n" + "="*60)
                
            except KeyboardInterrupt:
                print("\n\n👋 Application interrupted. Goodbye!")
                break
            except Exception as e:
                print(f"\n❌ Unexpected error: {str(e)}")
                input("Press Enter to continue...")

def main():
    """Main function"""
    try:
        cli = ProductComparisonCLI()
        cli.run()
    except Exception as e:
        print(f"❌ Application error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()

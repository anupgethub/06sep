#!/usr/bin/env python3
"""
Demo script for Product Price Comparison App
This script demonstrates the core functionality without running the web server
"""

from product_scraper import ProductScraper
from product_comparator import ProductComparator
import json

def main():
    print("🚀 Product Price Comparison Demo")
    print("=" * 50)
    
    # Initialize components
    scraper = ProductScraper()
    comparator = ProductComparator()
    
    # Demo product search
    product_name = "OnePlus Nord"
    print(f"\n🔍 Searching for: {product_name}")
    print("-" * 30)
    
    # Search for products
    products = scraper.search_product(product_name)
    
    if not products:
        print("❌ No products found!")
        return
    
    print(f"✅ Found {len(products)} products across {len(set(p['seller'] for p in products))} sellers!")
    
    # Display top 5 products
    print(f"\n📋 Top 5 Products:")
    print("-" * 80)
    print(f"{'#':<2} {'Product Name':<35} {'Price':<10} {'Rating':<8} {'Seller':<12}")
    print("-" * 80)
    
    for i, product in enumerate(products[:5], 1):
        name = product['name'][:32] + "..." if len(product['name']) > 35 else product['name']
        price = f"${product['price']}"
        rating = f"{product['rating']}★"
        seller = product['seller']
        
        print(f"{i:<2} {name:<35} {price:<10} {rating:<8} {seller:<12}")
    
    # Demo product comparison
    print(f"\n📊 Comparing {min(5, len(products))} products...")
    print("-" * 30)
    
    selected_products = products[:5]
    comparison_data = comparator.compare_products(selected_products)
    
    if comparison_data:
        # Display summary
        summary = comparison_data['summary']
        print(f"\n📈 Summary Statistics:")
        print(f"   Total Products: {summary['total_products']}")
        print(f"   Price Range: ${summary['price_range']['min']:.2f} - ${summary['price_range']['max']:.2f}")
        print(f"   Average Price: ${summary['price_range']['avg']:.2f}")
        print(f"   Number of Sellers: {summary['sellers_count']}")
        
        # Display recommendations
        print(f"\n💡 Recommendations:")
        for rec in comparison_data['recommendations']:
            product = rec['product']
            print(f"   🎯 {rec['title']}")
            print(f"      {rec['reason']}")
            print(f"      Product: {product['name'][:50]}...")
            print(f"      Price: ${product['price']} | Seller: {product['seller']}")
            print()
        
        # Display seller analysis
        print(f"🏪 Seller Analysis:")
        seller_analysis = comparison_data['seller_analysis']
        for seller, stats in seller_analysis['sellers'].items():
            print(f"   📦 {seller}")
            print(f"      Avg Price: ${stats['avg_price']:.2f} | Products: {stats['product_count']}")
            print(f"      Avg Rating: {stats['avg_rating']:.1f}★ | Reviews: {stats['total_reviews']:,}")
            print()
    
    print("✅ Demo completed successfully!")
    print("\nTo run the full application:")
    print("   Web Interface: python app.py")
    print("   CLI Interface: python cli_app.py")

if __name__ == "__main__":
    main()

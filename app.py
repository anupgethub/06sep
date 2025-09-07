from flask import Flask, render_template, request, jsonify
import json
import os
from datetime import datetime
from product_scraper import ProductScraper
from product_comparator import ProductComparator

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'

# Initialize scraper and comparator
scraper = ProductScraper()
comparator = ProductComparator()

@app.route('/')
def index():
    """Main page with search interface"""
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search_products():
    """Search for products across different sellers"""
    try:
        data = request.get_json()
        product_name = data.get('product_name', '').strip()
        
        if not product_name:
            return jsonify({'error': 'Product name is required'}), 400
        
        # Search for products across different sellers
        products = scraper.search_product(product_name)
        
        # Save search results
        save_search_results(product_name, products)
        
        return jsonify({
            'success': True,
            'products': products,
            'search_term': product_name
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/compare', methods=['POST'])
def compare_products():
    """Compare selected products"""
    try:
        data = request.get_json()
        selected_products = data.get('selected_products', [])
        
        if not selected_products:
            return jsonify({'error': 'No products selected for comparison'}), 400
        
        # Compare products
        comparison_data = comparator.compare_products(selected_products)
        
        return jsonify({
            'success': True,
            'comparison': comparison_data
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/history')
def search_history():
    """Show search history"""
    try:
        history = load_search_history()
        return render_template('history.html', history=history)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def save_search_results(product_name, products):
    """Save search results to file"""
    history_file = 'search_history.json'
    
    # Load existing history
    if os.path.exists(history_file):
        with open(history_file, 'r') as f:
            history = json.load(f)
    else:
        history = []
    
    # Add new search
    search_entry = {
        'product_name': product_name,
        'timestamp': datetime.now().isoformat(),
        'results_count': len(products),
        'products': products[:5]  # Save first 5 results
    }
    
    history.append(search_entry)
    
    # Keep only last 20 searches
    if len(history) > 20:
        history = history[-20:]
    
    # Save updated history
    with open(history_file, 'w') as f:
        json.dump(history, f, indent=2)

def load_search_history():
    """Load search history from file"""
    history_file = 'search_history.json'
    
    if os.path.exists(history_file):
        with open(history_file, 'r') as f:
            return json.load(f)
    return []

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

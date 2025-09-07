# Product Price Comparison App

A modern web application that allows users to search for products across multiple sellers and compare prices, ratings, and features. Built with Python Flask and featuring a beautiful, responsive UI.

## Features

- 🔍 **Multi-Seller Search**: Search across Flipkart, Amazon India, Myntra, Snapdeal, Paytm Mall, JioMart, BigBasket, and Grofers
- 📊 **Smart Comparison**: Compare products based on price, rating, reviews, and features
- 📈 **Interactive Charts**: Visualize price distributions and seller comparisons
- 💡 **Smart Recommendations**: Get personalized recommendations for best value, budget, and quality options
- 📱 **Responsive Design**: Works perfectly on desktop, tablet, and mobile devices
- 📚 **Search History**: Track your previous searches and results
- 🎨 **Modern UI**: Beautiful gradient design with smooth animations

## Screenshots

The app features a modern interface with:
- Clean search interface with real-time results
- Interactive product cards with selection functionality
- Comprehensive comparison charts and statistics
- Search history tracking

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Setup Instructions

1. **Clone or download the project files**

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Open your browser**
   Navigate to `http://localhost:5000`

## Usage

### Basic Search
1. Enter a product name in the search box (e.g., "OnePlus Nord", "Samsung TV", "Nike shoes", "Kurta")
2. Click the search button or press Enter
3. View results from multiple sellers

### Product Comparison
1. Search for a product
2. Select products you want to compare by clicking on them
3. Click "Compare Selected Products" button
4. View detailed comparison with charts and recommendations

### Features Available
- **Price Analysis**: See price ranges, averages, and distributions
- **Rating Comparison**: Compare product ratings and review counts
- **Seller Analysis**: Compare average prices and ratings by seller
- **Smart Recommendations**: Get suggestions for best budget, quality, and value options
- **Interactive Charts**: Price distribution, price vs rating scatter plots, seller comparisons

## Project Structure

```
product-comparison-app/
├── app.py                 # Main Flask application
├── product_scraper.py     # Product search and scraping logic
├── product_comparator.py  # Product comparison and analysis
├── requirements.txt       # Python dependencies
├── templates/
│   ├── index.html        # Main search interface
│   └── history.html      # Search history page
└── README.md             # This file
```

## Technical Details

### Backend (Python/Flask)
- **Flask**: Web framework for the application
- **Pandas**: Data analysis and manipulation
- **Plotly**: Interactive chart generation
- **Requests & BeautifulSoup**: Web scraping capabilities
- **Fake UserAgent**: Rotating user agents for web requests

### Frontend (HTML/CSS/JavaScript)
- **Bootstrap 5**: Responsive UI framework
- **Font Awesome**: Icons
- **Plotly.js**: Interactive charts
- **Custom CSS**: Modern gradient design and animations

### Key Components

#### Product Scraper (`product_scraper.py`)
- Simulates searching across multiple e-commerce sites
- Generates realistic mock data for demonstration
- Configurable seller list
- Rate limiting and respectful scraping practices

#### Product Comparator (`product_comparator.py`)
- Analyzes product data using pandas
- Generates comprehensive comparison metrics
- Creates interactive charts with Plotly
- Provides smart recommendations

#### Web Interface (`templates/`)
- Modern, responsive design
- Real-time search and comparison
- Interactive product selection
- Search history tracking

## Customization

### Adding New Sellers
Edit the `sellers` dictionary in `product_scraper.py`:

```python
self.sellers = {
    'newseller': {
        'name': 'New Seller',
        'base_url': 'https://www.newseller.in',
        'search_url': 'https://www.newseller.in/search',
        'enabled': True
    }
}
```

### Modifying Comparison Metrics
Update the `comparison_metrics` list in `product_comparator.py`:

```python
self.comparison_metrics = [
    'price', 'rating', 'reviews_count', 'discount_percent', 'new_metric'
]
```

### Styling Changes
Modify the CSS variables in the HTML templates:

```css
:root {
    --primary-color: #your-color;
    --secondary-color: #your-color;
    --accent-color: #your-color;
}
```

## Real-World Implementation

For production use, you would need to:

1. **Replace mock data with real scraping**:
   - Implement actual web scraping for each seller
   - Handle CAPTCHAs and anti-bot measures
   - Respect robots.txt and rate limits

2. **Add database storage**:
   - Store search history in a database
   - Cache product data to reduce API calls
   - Implement user accounts and preferences

3. **Enhance security**:
   - Add input validation and sanitization
   - Implement rate limiting
   - Add CSRF protection

4. **Performance optimization**:
   - Implement caching strategies
   - Use async/await for concurrent requests
   - Add CDN for static assets

## Troubleshooting

### Common Issues

1. **Port already in use**
   ```bash
   # Change port in app.py
   app.run(debug=True, host='0.0.0.0', port=5001)
   ```

2. **Missing dependencies**
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

3. **Import errors**
   - Ensure you're using Python 3.8+
   - Check that all packages are installed correctly

### Browser Compatibility
- Chrome/Chromium (recommended)
- Firefox
- Safari
- Edge

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is for educational purposes. Please respect the terms of service of any websites you scrape.

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review the code comments
3. Create an issue with detailed information

---

**Note**: This application uses mock data for demonstration purposes. In a real-world scenario, you would need to implement actual web scraping or use official APIs from the respective e-commerce platforms.

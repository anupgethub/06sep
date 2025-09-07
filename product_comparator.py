import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import json

class ProductComparator:
    def __init__(self):
        self.comparison_metrics = [
            'price', 'rating', 'reviews_count', 'discount_percent'
        ]
    
    def compare_products(self, products):
        """Compare selected products and generate analysis"""
        if not products:
            return {}
        
        # Convert to DataFrame for easier analysis
        df = pd.DataFrame(products)
        
        comparison_data = {
            'summary': self._generate_summary(df),
            'price_analysis': self._analyze_prices(df),
            'rating_analysis': self._analyze_ratings(df),
            'seller_analysis': self._analyze_sellers(df),
            'charts': self._generate_charts(df),
            'recommendations': self._generate_recommendations(df)
        }
        
        return comparison_data
    
    def _generate_summary(self, df):
        """Generate summary statistics"""
        summary = {
            'total_products': len(df),
            'price_range': {
                'min': float(df['price'].min()),
                'max': float(df['price'].max()),
                'avg': float(df['price'].mean()),
                'median': float(df['price'].median())
            },
            'rating_range': {
                'min': float(df['rating'].min()),
                'max': float(df['rating'].max()),
                'avg': float(df['rating'].mean())
            },
            'sellers_count': df['seller'].nunique(),
            'products_on_sale': int(df.get('is_on_sale', False).sum()) if 'is_on_sale' in df.columns else 0
        }
        
        return summary
    
    def _analyze_prices(self, df):
        """Analyze price distribution and trends"""
        price_analysis = {
            'cheapest_product': df.loc[df['price'].idxmin()].to_dict(),
            'most_expensive_product': df.loc[df['price'].idxmax()].to_dict(),
            'price_distribution': {
                'under_50': int((df['price'] < 50).sum()),
                '50_100': int(((df['price'] >= 50) & (df['price'] < 100)).sum()),
                '100_200': int(((df['price'] >= 100) & (df['price'] < 200)).sum()),
                '200_500': int(((df['price'] >= 200) & (df['price'] < 500)).sum()),
                'over_500': int((df['price'] >= 500).sum())
            },
            'best_value': self._find_best_value(df)
        }
        
        return price_analysis
    
    def _analyze_ratings(self, df):
        """Analyze rating distribution"""
        rating_analysis = {
            'highest_rated': df.loc[df['rating'].idxmax()].to_dict(),
            'rating_distribution': {
                'excellent_4_5': int((df['rating'] >= 4.5).sum()),
                'good_4_4_5': int(((df['rating'] >= 4.0) & (df['rating'] < 4.5)).sum()),
                'average_3_5_4': int(((df['rating'] >= 3.5) & (df['rating'] < 4.0)).sum()),
                'below_average': int((df['rating'] < 3.5).sum())
            }
        }
        
        return rating_analysis
    
    def _analyze_sellers(self, df):
        """Analyze seller performance"""
        seller_stats = df.groupby('seller').agg({
            'price': ['mean', 'min', 'max', 'count'],
            'rating': 'mean',
            'reviews_count': 'sum'
        }).round(2)
        
        seller_analysis = {
            'seller_count': len(seller_stats),
            'sellers': {}
        }
        
        for seller in seller_stats.index:
            seller_analysis['sellers'][seller] = {
                'avg_price': float(seller_stats.loc[seller, ('price', 'mean')]),
                'min_price': float(seller_stats.loc[seller, ('price', 'min')]),
                'max_price': float(seller_stats.loc[seller, ('price', 'max')]),
                'product_count': int(seller_stats.loc[seller, ('price', 'count')]),
                'avg_rating': float(seller_stats.loc[seller, ('rating', 'mean')]),
                'total_reviews': int(seller_stats.loc[seller, ('reviews_count', 'sum')])
            }
        
        return seller_analysis
    
    def _find_best_value(self, df):
        """Find the best value product (good rating, reasonable price)"""
        # Calculate value score (rating / normalized price)
        price_normalized = (df['price'] - df['price'].min()) / (df['price'].max() - df['price'].min())
        value_score = df['rating'] / (price_normalized + 0.1)  # Add small constant to avoid division by zero
        
        best_value_idx = value_score.idxmax()
        return df.loc[best_value_idx].to_dict()
    
    def _generate_charts(self, df):
        """Generate interactive charts for visualization"""
        charts = {}
        
        # Price distribution chart
        fig_price = px.histogram(df, x='price', nbins=10, 
                               title='Price Distribution',
                               labels={'price': 'Price ($)', 'count': 'Number of Products'})
        charts['price_distribution'] = fig_price.to_json()
        
        # Price vs Rating scatter plot
        fig_scatter = px.scatter(df, x='price', y='rating', 
                               color='seller', size='reviews_count',
                               title='Price vs Rating by Seller',
                               labels={'price': 'Price ($)', 'rating': 'Rating'})
        charts['price_vs_rating'] = fig_scatter.to_json()
        
        # Seller comparison chart
        seller_avg = df.groupby('seller')['price'].mean().reset_index()
        fig_seller = px.bar(seller_avg, x='seller', y='price',
                           title='Average Price by Seller',
                           labels={'seller': 'Seller', 'price': 'Average Price ($)'})
        charts['seller_comparison'] = fig_seller.to_json()
        
        return charts
    
    def _generate_recommendations(self, df):
        """Generate recommendations based on analysis"""
        recommendations = []
        
        # Cheapest option
        cheapest = df.loc[df['price'].idxmin()]
        recommendations.append({
            'type': 'budget',
            'title': 'Best Budget Option',
            'product': cheapest.to_dict(),
            'reason': f"Lowest price at ${cheapest['price']} with {cheapest['rating']}★ rating"
        })
        
        # Best rated option
        best_rated = df.loc[df['rating'].idxmax()]
        recommendations.append({
            'type': 'quality',
            'title': 'Highest Rated Option',
            'product': best_rated.to_dict(),
            'reason': f"Highest rating at {best_rated['rating']}★ with {best_rated['reviews_count']} reviews"
        })
        
        # Best value option
        best_value = self._find_best_value(df)
        recommendations.append({
            'type': 'value',
            'title': 'Best Value for Money',
            'product': best_value,
            'reason': f"Great balance of price (${best_value['price']}) and rating ({best_value['rating']}★)"
        })
        
        # Check for deals
        if 'is_on_sale' in df.columns and df['is_on_sale'].any():
            sale_products = df[df['is_on_sale'] == True]
            if not sale_products.empty:
                best_deal = sale_products.loc[sale_products['price'].idxmin()]
                recommendations.append({
                    'type': 'deal',
                    'title': 'Best Deal Available',
                    'product': best_deal.to_dict(),
                    'reason': f"On sale with {best_deal.get('discount_percent', 0)}% discount"
                })
        
        return recommendations
    
    def export_comparison(self, comparison_data, format='json'):
        """Export comparison data in specified format"""
        if format == 'json':
            return json.dumps(comparison_data, indent=2)
        elif format == 'csv':
            # Convert to CSV format for selected data
            products_df = pd.DataFrame(comparison_data.get('products', []))
            return products_df.to_csv(index=False)
        else:
            raise ValueError(f"Unsupported format: {format}")

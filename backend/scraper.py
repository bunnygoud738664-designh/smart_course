import requests
from bs4 import BeautifulSoup
import random

def scrape_coursera(query):
    # This is a mock scraper for demonstration purposes.
    # In a real scenario, you would use headers and handle pagination/dynamic content.
    # Libraries like Playwright are better for JS-heavy sites like Coursera.
    
    # Simulating data for demo
    courses = [
        {
            "title": f"Complete Python Bootcamp for {query}",
            "provider": "Coursera",
            "price": "Free",
            "level": "Beginner",
            "rating": 4.8,
            "url": "https://www.coursera.org",
            "has_certificate": True,
            "category": "Programming"
        },
        {
            "title": f"Data Science Specialization - {query}",
            "provider": "Coursera",
            "price": "Paid",
            "level": "Intermediate",
            "rating": 4.5,
            "url": "https://www.coursera.org",
            "has_certificate": True,
            "category": "Data Science"
        }
    ]
    return courses

def scrape_udemy(query):
    courses = [
        {
            "title": f"Machine Learning A-Z: {query}",
            "provider": "Udemy",
            "price": "Paid",
            "level": "Advanced",
            "rating": 4.7,
            "url": "https://www.udemy.com",
            "has_certificate": True,
            "category": "AI"
        },
        {
            "title": f"Web Development 2024: {query}",
            "provider": "Udemy",
            "price": "Free",
            "level": "Beginner",
            "rating": 4.9,
            "url": "https://www.udemy.com",
            "has_certificate": False,
            "category": "Web Dev"
        }
    ]
    return courses

def get_all_courses(query):
    # Expanded seed data for better demo
    all_courses = [
        {"title": "Python for Data Science", "provider": "Coursera", "price": "Free", "level": "Beginner", "rating": 4.8, "url": "https://www.coursera.org", "has_certificate": True, "category": "Data Science"},
        {"title": "Advanced Java Programming", "provider": "Udemy", "price": "Paid", "level": "Advanced", "rating": 4.7, "url": "https://www.udemy.com", "has_certificate": True, "category": "Programming"},
        {"title": "React.js Masterclass", "provider": "Coursera", "price": "Paid", "level": "Intermediate", "rating": 4.9, "url": "https://www.coursera.org", "has_certificate": False, "category": "Web Dev"},
        {"title": "Introduction to HTML/CSS", "provider": "Udemy", "price": "Free", "level": "Beginner", "rating": 4.5, "url": "https://www.udemy.com", "has_certificate": False, "category": "Web Dev"},
        {"title": "Machine Learning by Andrew Ng", "provider": "Coursera", "price": "Free", "level": "Intermediate", "rating": 5.0, "url": "https://www.coursera.org", "has_certificate": True, "category": "AI"},
        {"title": "Full-Stack Web Development", "provider": "Udemy", "price": "Paid", "level": "Intermediate", "rating": 4.6, "url": "https://www.udemy.com", "has_certificate": True, "category": "Web Dev"},
    ]
    
    # Simple filtering for the mock demo
    query = query.lower()
    return [c for c in all_courses if query in c['title'].lower() or query in c['category'].lower() or not query]

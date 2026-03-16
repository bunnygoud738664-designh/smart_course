# Vector DB Fallback (Robust Implementation for experimental Python environments)
# This module provides a similarity-based search without the dependency on ChromaDB,
# which has compatibility issues with Python 3.14.

def search_courses(query, courses_list, n_results=5):
    """
    A simple similarity search fallback that matches keywords in the query 
    against course titles and categories.
    """
    if not query:
        return courses_list[:n_results]
    
    query = query.lower()
    scored_courses = []
    
    for course in courses_list:
        score = 0
        title = course.title.lower() if hasattr(course, 'title') else course['title'].lower()
        category = course.category.lower() if hasattr(course, 'category') else course['category'].lower()
        
        # Exact keyword matches
        keywords = query.split()
        for kw in keywords:
            if kw in title:
                score += 10
            if kw in category:
                score += 5
        
        # Precise exact phrase match
        if query in title:
            score += 20
            
        scored_courses.append((score, course))
    
    # Sort by score (descending)
    scored_courses.sort(key=lambda x: x[0], reverse=True)
    
    # Return top results
    return [c[1] for c in scored_courses if c[0] > 0 or not query]

def add_courses_to_vector_db(courses):
    # This is a no-op in the fallback implementation
    pass

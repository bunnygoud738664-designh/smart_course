import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { Search, Filter, BookOpen, Star, Award, ExternalLink, ShieldCheck, Zap } from 'lucide-react';

const API_BASE_URL = 'http://localhost:8000';

function App() {
  const [courses, setCourses] = useState([]);
  const [loading, setLoading] = useState(false);
  const [searchQuery, setSearchQuery] = useState('');
  const [filters, setFilters] = useState({
    level: '',
    budget: '',
    has_certificate: ''
  });

  const fetchCourses = async (query = '', currentFilters = filters) => {
    setLoading(true);
    try {
      const params = new URLSearchParams();
      if (query) params.append('prompt', query);
      if (currentFilters.level) params.append('level', currentFilters.level);
      if (currentFilters.budget) params.append('budget', currentFilters.budget);
      if (currentFilters.has_certificate !== '') params.append('has_certificate', currentFilters.has_certificate);

      const response = await axios.get(`${API_BASE_URL}/search?${params.toString()}`);
      setCourses(response.data);
    } catch (error) {
      console.error("Error fetching courses:", error);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchCourses();
  }, []);

  const handleSearch = (e) => {
    e.preventDefault();
    fetchCourses(searchQuery);
  };

  const handleFilterChange = (name, value) => {
    const newFilters = { ...filters, [name]: value };
    setFilters(newFilters);
    fetchCourses(searchQuery, newFilters);
  };

  const freeCount = courses.filter(c => c.price === 'Free').length;
  const paidCount = courses.filter(c => c.price !== 'Free').length;

  return (
    <div className="min-h-screen">
      {/* Navigation */}
      <nav className="glass-effect mt-4 mx-4 px-8 py-4 flex justify-between items-center sticky top-4 z-50">
        <div className="flex items-center gap-2">
          <Zap className="text-primary w-8 h-8" />
          <span className="text-2xl font-bold tracking-tight">SmartCourse</span>
        </div>
        <div className="flex gap-8 font-semibold">
          <a href="#" className="hover:text-primary transition-colors">Courses</a>
          <a href="#" className="hover:text-primary transition-colors">Dashboards</a>
          <a href="#" className="hover:text-primary transition-colors">Pricing</a>
        </div>
        <button className="btn btn-primary">Login</button>
      </nav>

      {/* Hero Section */}
      <header className="hero container">
        <h1 className="animate-fade-in">Find Your Perfect Path</h1>
        <p className="animate-fade-in" style={{ animationDelay: '0.1s' }}>
          Discover the best courses across the web using AI-powered search.
          Tell us what you want to learn, and we'll do the rest.
        </p>

        <form onSubmit={handleSearch} className="search-container glass-effect animate-fade-in" style={{ animationDelay: '0.2s' }}>
          <Search className="text-text-muted w-6 h-6 ml-2" />
          <input
            type="text"
            placeholder="Search with intent: 'I want to be a Data Scientist' or 'Learn Python for free'..."
            className="search-input"
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
          />
          <button type="submit" className="btn btn-primary ml-2">Search</button>
        </form>

        <div className="filters-grid max-w-4xl mx-auto animate-fade-in" style={{ animationDelay: '0.3s' }}>
          <div className="filter-group">
            <select value={filters.level} onChange={(e) => handleFilterChange('level', e.target.value)}>
              <option value="">Skill Level</option>
              <option value="Beginner">Beginner</option>
              <option value="Intermediate">Intermediate</option>
              <option value="Advanced">Advanced</option>
            </select>
          </div>
          <div className="filter-group">
            <select value={filters.budget} onChange={(e) => handleFilterChange('budget', e.target.value)}>
              <option value="">Pricing</option>
              <option value="Free">Free</option>
              <option value="Paid">Paid</option>
            </select>
          </div>
          <div className="filter-group">
            <select value={filters.has_certificate} onChange={(e) => handleFilterChange('has_certificate', e.target.value)}>
              <option value="">Certificate</option>
              <option value="true">Include Certificate</option>
              <option value="false">No Certificate Necessary</option>
            </select>
          </div>
        </div>
      </header>

      {/* Results Summary */}
      <div className="container mb-8">
        <div className="flex items-center gap-6 animate-fade-in" style={{ animationDelay: '0.4s' }}>
          <div className="glass-effect px-6 py-3 flex items-center gap-3">
            <BookOpen className="text-primary w-5 h-5" />
            <span className="text-lg font-bold">{courses.length} <span className="text-text-muted font-normal">Total Results</span></span>
          </div>
          <div className="glass-effect px-6 py-3 flex items-center gap-3">
            <ShieldCheck className="text-green-400 w-5 h-5" />
            <span className="text-lg font-bold">{freeCount} <span className="text-text-muted font-normal">Free Courses</span></span>
          </div>
          <div className="glass-effect px-6 py-3 flex items-center gap-3">
            <Star className="text-yellow-400 w-5 h-5" />
            <span className="text-lg font-bold">{paidCount} <span className="text-text-muted font-normal">Premium Courses</span></span>
          </div>
        </div>
      </div>

      {/* Course List */}
      <main className="container">
        {loading ? (
          <div className="flex justify-center p-20">
            <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-primary"></div>
          </div>
        ) : (
          <div className="course-grid">
            {courses.length > 0 ? (
              courses.map((course, index) => (
                <div key={index} className="course-card animate-fade-in" style={{ animationDelay: `${0.1 * (index % 5)}s` }}>
                  <div className="course-card-content">
                    <div className="course-badges">
                      <span className="badge badge-blue">{course.provider}</span>
                      <span className="badge badge-pink">{course.level}</span>
                      {course.has_certificate && <span className="badge badge-green">Certificate</span>}
                    </div>
                    <h3 className="course-title">{course.title}</h3>
                    <p className="course-provider">{course.category}</p>

                    <div className="flex items-center gap-1 text-yellow-400 mb-4">
                      <Star size={16} fill="currentColor" />
                      <span className="text-sm font-bold">{course.rating}</span>
                      <span className="text-text-muted text-xs font-normal">(1.2k reviews)</span>
                    </div>

                    <div className="course-meta">
                      <span className="course-price">{course.price === 'Free' ? 'FREE' : course.price}</span>
                      <a href={course.url} target="_blank" rel="noopener noreferrer" className="flex items-center gap-2 text-primary hover:text-white transition-colors font-semibold">
                        View Course <ExternalLink size={16} />
                      </a>
                    </div>
                  </div>
                </div>
              ))
            ) : (
              <div className="col-span-full text-center p-20 glass-effect">
                <p className="text-xl text-text-muted">No courses found matching your criteria. Try adjusting your search or filters.</p>
              </div>
            )}
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="border-t border-border mt-20 py-12 text-center text-text-muted">
        <div className="container">
          <p>© 2026 SmartCourse AI. Built for learners around the world.</p>
        </div>
      </footer>
    </div>
  );
}

export default App;

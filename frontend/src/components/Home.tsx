import React, { useEffect, useState } from 'react';
import { useAuth } from '../context/AuthContext';
import { Link } from 'react-router-dom';
import api from '../api';

interface Book {
    id: number;
    title: string;
    author: string;
    genre: string;
}

const Home: React.FC = () => {
    const { user, isAuthenticated, logout } = useAuth();
    const [books, setBooks] = useState<Book[]>([]);
    const [searchTerm, setSearchTerm] = useState('');
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        if (isAuthenticated && !loading) {
            setLoading(true);
            api.get('/books/')
                .then(res => setBooks(res.data))
                .catch(err => console.error("Fetch error:", err))
                .finally(() => setLoading(false));
        } else if (!isAuthenticated) {
            setLoading(false);
        }
    }, [isAuthenticated, loading]);

    const handleDelete = async (id: number) => {
        if (window.confirm("Delete this book?")) {
            try {
                await api.delete(`/books/${id}`);
                setBooks(prev => prev.filter(b => b.id !== id));
            } catch (err) {
                alert("Delete failed. Check if backend route exists.");
            }
        }
    };

    // Filter logic
    const filteredBooks = books.filter(book => {
        // Safety check: convert everything to strings before searching
        const title = String(book.title || '').toLowerCase();
        const authorName = typeof book.author === 'object' 
            ? String((book.author as any).name || '').toLowerCase() 
            : String(book.author || '').toLowerCase();
            
        return title.includes(searchTerm.toLowerCase()) || authorName.includes(searchTerm.toLowerCase());
    });
    
    return (
        <div style={{ padding: '40px', maxWidth: '900px', margin: '0 auto' }}>
            <header style={{ display: 'flex', justifyContent: 'space-between', borderBottom: '2px solid #eee', paddingBottom: '20px' }}>
                <h1>📚 My Library</h1>
                {isAuthenticated && user && (
                    <div>
                        {/* CRITICAL: Only render strings, never the 'user' object itself */}
                        <span>Hi, <strong>{typeof user.full_name === 'string' ? user.full_name : user.email}</strong></span>
                        <button onClick={logout} style={{ marginLeft: '15px' }}>Logout</button>
                    </div>
                )}
            </header>

            <div style={{ marginTop: '20px', display: 'flex', gap: '15px' }}>
                <input 
                    type="text" 
                    placeholder="Search books..." 
                    style={{ flex: 1, padding: '10px', borderRadius: '8px', border: '1px solid #ccc' }}
                    onChange={(e) => setSearchTerm(e.target.value)}
                />
                <Link to="/add-book">
                    <button style={{ backgroundColor: '#2196F3', color: 'white', padding: '10px 15px', borderRadius: '8px', border: 'none', cursor: 'pointer' }}>
                        + Add Book
                    </button>
                </Link>
            </div>

            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(250px, 1fr))', gap: '20px', marginTop: '30px' }}>
                {loading ? <p>Loading...</p> : filteredBooks.map(book => (
                    <div key={book.id} style={{ border: '1px solid #ddd', padding: '20px', borderRadius: '12px' }}>
                        <h3 style={{ margin: '0 0 10px 0' }}>{String(book.title)}</h3>
                        <p>By {String(book.author)}</p>
                        <button 
                            onClick={() => handleDelete(book.id)}
                            style={{ marginTop: '10px', color: 'red', border: '1px solid red', background: 'none', cursor: 'pointer' }}
                        >
                            Delete
                        </button>
                    </div>
                ))}
            </div>
        </div>
    );
};

export default Home;
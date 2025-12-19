import React, { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import { getAuthorProfile, getAuthorBooks } from '../api';

interface Author {
  id: number;
  email: string;
  name?: string;
}

interface Book {
  id: number;
  title: string;
  description?: string;
}

const AuthorProfile: React.FC = () => {
  const { authorId } = useParams<{ authorId: string }>();
  const [author, setAuthor] = useState<Author | null>(null);
  const [books, setBooks] = useState<Book[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (authorId) {
      fetchAuthorData();
    }
  }, [authorId]);

  const fetchAuthorData = async () => {
    try {
      const [authorResponse, booksResponse] = await Promise.all([
        getAuthorProfile(parseInt(authorId!)),
        getAuthorBooks(parseInt(authorId!))
      ]);

      setAuthor(authorResponse.data.author);
      setBooks(booksResponse.data);
    } catch (err: any) {
      console.error("Error fetching author data:", err);
      setError("Failed to load author profile");
    } finally {
      setLoading(false);
    }
  };

  if (loading) return <div style={{ padding: '20px' }}>Loading author profile...</div>;
  if (error) return <div style={{ padding: '20px', color: 'red' }}>{error}</div>;
  if (!author) return <div style={{ padding: '20px' }}>Author not found</div>;

  return (
    <div style={{ padding: '20px', fontFamily: 'sans-serif' }}>
      <h1>{author.name || author.email}</h1>
      <p><strong>Email:</strong> {author.email}</p>

      <div style={{ marginTop: '30px' }}>
        <h2>Books by {author.name || author.email} ({books.length})</h2>

        {books.length === 0 ? (
          <p>This author hasn't published any books yet.</p>
        ) : (
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(300px, 1fr))', gap: '20px', marginTop: '20px' }}>
            {books.map((book) => (
              <div key={book.id} style={{ border: '1px solid #ddd', borderRadius: '8px', padding: '15px' }}>
                <h3 style={{ marginTop: '0' }}>
                  <a href={`/books/${book.id}`} style={{ textDecoration: 'none', color: '#007bff' }}>
                    {book.title}
                  </a>
                </h3>
                {book.description && (
                  <p style={{ color: '#666', marginBottom: '0' }}>
                    {book.description.length > 150
                      ? `${book.description.substring(0, 150)}...`
                      : book.description
                    }
                  </p>
                )}
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

export default AuthorProfile;

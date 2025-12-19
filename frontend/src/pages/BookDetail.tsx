import React, { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import api from '../api';
import BookReviews from '../components/BookReviews';

interface Book {
  id: number;
  title: string;
  description?: string;
  author_id: number;
  author: {
    id: number;
    email: string;
  };
}

const BookDetail: React.FC = () => {
  const { bookId } = useParams<{ bookId: string }>();
  const [book, setBook] = useState<Book | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (bookId) {
      fetchBook();
    }
  }, [bookId]);

  const fetchBook = async () => {
    try {
      const response = await api.get(`/books/${bookId}`);
      setBook(response.data);
    } catch (err: any) {
      console.error("Error fetching book:", err);
      setError("Failed to load book details");
    } finally {
      setLoading(false);
    }
  };

  if (loading) return <div style={{ padding: '20px' }}>Loading book details...</div>;
  if (error) return <div style={{ padding: '20px', color: 'red' }}>{error}</div>;
  if (!book) return <div style={{ padding: '20px' }}>Book not found</div>;

  return (
    <div style={{ padding: '20px', fontFamily: 'sans-serif' }}>
      <h1>{book.title}</h1>
      <p><strong>Author:</strong> <a href={`/authors/${book.author_id}`}>{book.author.email}</a></p>
      {book.description && (
        <div style={{ marginTop: '20px', marginBottom: '30px' }}>
          <h3>Description</h3>
          <p>{book.description}</p>
        </div>
      )}

      <BookReviews bookId={book.id} />
    </div>
  );
};

export default BookDetail;

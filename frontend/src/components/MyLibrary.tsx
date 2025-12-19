import React, { useEffect, useState } from 'react';
import { getGroupedReadingList, moveToCurrent, completeReading } from '../api';

interface Book {
  id: number;
  title: string;
  author: string;
  status: string;
}

interface GroupedBooks {
  tbr: Book[];
  currently_reading: Book[];
  history: Book[];
}

const MyLibrary: React.FC = () => {
  const [groupedBooks, setGroupedBooks] = useState<GroupedBooks>({ tbr: [], currently_reading: [], history: [] });
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetchBooks = async () => {
    try {
      console.log("Fetching grouped books...");
      const response = await getGroupedReadingList();
      console.log("Backend Response Data:", response.data);
      setGroupedBooks(response.data);
    } catch (err: any) {
      console.error("Fetch error:", err);
      setError(err.response?.status === 401 ? "Session expired" : "Failed to load library");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchBooks();
  }, []);

  const handleMoveToCurrent = async (id: number) => {
    try {
      await moveToCurrent(id);
      fetchBooks(); // Refresh the list
    } catch (err: any) {
      console.error("Move to current error:", err);
      alert("Failed to move book to Currently Reading");
    }
  };

  const handleComplete = async (id: number) => {
    try {
      await completeReading(id);
      fetchBooks(); // Refresh the list
    } catch (err: any) {
      console.error("Complete reading error:", err);
      alert("Failed to mark book as completed");
    }
  };

  if (loading) return <div style={{padding: '20px'}}>Loading library...</div>;
  if (error) return <div style={{padding: '20px', color: 'red'}}>{error}</div>;

  const renderBookSection = (title: string, books: Book[], actionButton?: (book: Book) => React.ReactElement) => (
    <div style={{ marginBottom: '30px' }}>
      <h2>{title} ({books.length})</h2>
      {books.length === 0 ? (
        <p>No books in this section.</p>
      ) : (
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(250px, 1fr))', gap: '15px' }}>
          {books.map((book) => (
            <div key={book.id} style={{ border: '1px solid #ddd', padding: '15px', borderRadius: '8px' }}>
              <h3>{book.title}</h3>
              <p>By: {book.author}</p>
              {actionButton && actionButton(book)}
            </div>
          ))}
        </div>
      )}
    </div>
  );

  return (
    <div style={{ padding: '20px', fontFamily: 'sans-serif' }}>
      <h1>My Library</h1>
      <button onClick={() => window.location.href='/add-book'} style={{marginBottom: '20px'}}>
        + Add Book
      </button>

      {renderBookSection(
        "To Be Read",
        groupedBooks.tbr,
        (book) => (
          <button
            onClick={() => handleMoveToCurrent(book.id)}
            style={{ marginTop: '10px', padding: '5px 10px', background: '#007bff', color: 'white', border: 'none', borderRadius: '4px' }}
          >
            Start Reading
          </button>
        )
      )}

      {renderBookSection(
        "Currently Reading",
        groupedBooks.currently_reading,
        (book) => (
          <button
            onClick={() => handleComplete(book.id)}
            style={{ marginTop: '10px', padding: '5px 10px', background: '#28a745', color: 'white', border: 'none', borderRadius: '4px' }}
          >
            Mark as Completed
          </button>
        )
      )}

      {renderBookSection("History", groupedBooks.history)}
    </div>
  );
};

export default MyLibrary;

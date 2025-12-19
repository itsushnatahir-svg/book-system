import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import api from '../api';

const AddBook = () => {
  const [title, setTitle] = useState('');
  const [author, setAuthor] = useState('');
  const [description, setDescription] = useState('');
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);

    try {
      // Send to /books endpoint with title, description, and author_id
      await api.post('/books', {
        title: title,
        description: description
      });

      // Redirect to My Library to see the result
      navigate('/my-library');
    } catch (err) {
      console.error("Error adding book:", err);
      alert("Failed to add book. Make sure all fields are filled.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ maxWidth: '400px', margin: '0 auto' }}>
      <h2>Add a New Book</h2>
      <form onSubmit={handleSubmit} style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
        <input
          type="text"
          placeholder="Book Title"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          required
        />
        <input
          type="text"
          placeholder="Author"
          value={author}
          onChange={(e) => setAuthor(e.target.value)}
          required
        />
        <textarea
          placeholder="Description"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          required
        />

        <button type="submit" disabled={loading}>
          {loading ? 'Adding...' : 'Add to My Library'}
        </button>
      </form>
    </div>
  );
};

export default AddBook;

import React, { useEffect, useState } from 'react';
import api from '../api';
import { useAuth } from '../context/AuthContext';

interface ReadingListItem {
  id: number;
  user_id: number;
  title: string;
  author: string;
  status: string;
}

const ReadingList = () => {
  const { user } = useAuth();
  const [items, setItems] = useState<ReadingListItem[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    const fetchList = async () => {
      try {
        const response = await api.get('/reading-list/');
        console.log("Raw Data:", response.data);
        setItems(response.data);
      } catch (err) {
        setError('Failed to load your reading list. Are you logged in?');
        console.error(err);
      } finally {
        setLoading(false);
      }
    };

    fetchList();
  }, []);

  const handleDelete = async (bookId: number) => {
    try {
      await api.delete(`/reading-list/${bookId}`);
      setItems(items.filter(item => item.id !== bookId));
      alert('Book deleted successfully!');
    } catch (err) {
      console.error('Failed to delete item:', err);
      setError('Failed to delete item');
    }
  };

  const toggleStatus = async (item: ReadingListItem) => {
    try {
      const newStatus = item.status === 'Want to Read' ? 'Finished' : 'Want to Read';
      await api.patch(`/reading-list/${item.id}`, { status: newStatus });
      setItems(items.map(i => i.id === item.id ? { ...i, status: newStatus } : i));
      alert('Book status updated successfully!');
    } catch (err) {
      console.error('Failed to update status:', err);
      setError('Failed to update status');
    }
  };

  if (loading) return <div className="p-8 text-center">Loading your library...</div>;

  return (
    <div className="container mx-auto p-6">
      <h1 className="text-2xl font-bold mb-6">{user?.name}'s Reading List</h1>

      {error && <p className="text-red-500 mb-4">{error}</p>}

      {items.length === 0 ? (
        <p className="text-gray-500">Your library is empty! Add your first book to get started.</p>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {items.map((item) => {
            if (!item) return null;
            return (
              <div key={item?.id} className="border rounded-lg p-4 shadow-sm hover:shadow-md transition">
                <h3 className="font-semibold text-lg">{item?.title || "No Title"}</h3>
                <p className="text-gray-600 mb-2">by {item?.author || "Unknown"}</p>
                <span className="px-2 py-1 bg-blue-100 text-blue-800 text-xs rounded-full uppercase">
                  {item?.status?.replace('_', ' ') || "N/A"}
                </span>
                <div className="mt-4 flex gap-2">
                  <button
                    onClick={() => toggleStatus(item)}
                    className="px-3 py-1 bg-green-500 text-white text-xs rounded hover:bg-green-600"
                  >
                    Mark as Finished
                  </button>
                  <button
                    onClick={() => handleDelete(item.id)}
                    className="px-3 py-1 bg-red-500 text-white text-xs rounded hover:bg-red-600"
                  >
                    Delete
                  </button>
                </div>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
};

export default ReadingList;

import React from 'react';
import { Routes, Route, Navigate, Link } from 'react-router-dom';
import { useAuth } from './context/AuthContext';
import Home from './components/Home';
import Login from './components/Login';
import Register from './components/Register';
import AddBook from './components/AddBook';
import ReadingList from './pages/ReadingList';
import MyLibrary from './components/MyLibrary';

// A simple wrapper to protect routes
const ProtectedRoute = ({ children }: { children: React.ReactElement }) => {
  const { isAuthenticated, isLoading } = useAuth();
  
  if (isLoading) return <div>Loading...</div>;
  return isAuthenticated ? children : <Navigate to="/login" />;
};

const App: React.FC = () => {
  const { isAuthenticated, logout } = useAuth();

  return (
    // REMOVE THE <Router> TAG FROM HERE
    <div className="App">
      {/* --- NAVIGATION BAR --- */}
      <nav style={{ 
        padding: '1rem', 
        background: '#f8f9fa', 
        display: 'flex', 
        gap: '15px', 
        borderBottom: '1px solid #ddd' 
      }}>
        <Link to="/">Home</Link>
        
        {isAuthenticated && (
          <>
            <Link to="/my-library" style={{ fontWeight: 'bold' }}>My Library</Link>
            <Link to="/add-book">Add Book</Link>
            <button onClick={logout} style={{ marginLeft: 'auto' }}>Logout</button>
          </>
        )}

        {!isAuthenticated && (
          <div style={{ marginLeft: 'auto' }}>
            <Link to="/login" style={{ marginRight: '10px' }}>Login</Link>
            <Link to="/register">Register</Link>
          </div>
        )}
      </nav>

      {/* --- PAGE CONTENT --- */}
      <div className="content" style={{ padding: '20px' }}>
        <Routes>
          <Route path="/" element={<ProtectedRoute><Home /></ProtectedRoute>} />
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />
          <Route path="/add-book" element={<ProtectedRoute><AddBook /></ProtectedRoute>} />
          <Route path="/my-library" element={<ProtectedRoute><ReadingList /></ProtectedRoute>} />
          <Route path="/my-library" element={<MyLibrary />} />
        </Routes>
      </div>
    </div>
    // REMOVE THE </Router> TAG FROM HERE
  );
};

export default App;
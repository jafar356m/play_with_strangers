import { Routes, Route, Navigate } from 'react-router-dom';
import { useSelector, useDispatch } from 'react-redux';
import { useEffect } from 'react';
import Navbar from './components/common/Navbar';
import HomePage from './pages/HomePage';
import Login from './components/auth/Login';
import Signup from './components/auth/Signup';
import TurfsPage from './pages/TurfsPage';
import MatchesPage from './pages/MatchesPage';
import CreateMatchPage from './pages/CreateMatchPage';
import MatchDetailPage from './pages/MatchDetailPage';
import MyMatchesPage from './pages/MyMatchesPage';
import ProfilePage from './pages/ProfilePage';
import { getProfile } from './store/slices/authSlice';

function ProtectedRoute({ children }) {
    const { isAuthenticated } = useSelector((state) => state.auth);
    return isAuthenticated ? children : <Navigate to="/login" />;
}

function App() {
    const dispatch = useDispatch();
    const { isAuthenticated } = useSelector((state) => state.auth);

    useEffect(() => {
        if (isAuthenticated) {
            dispatch(getProfile());
        }
    }, [isAuthenticated, dispatch]);

    return (
        <div className="min-h-screen bg-gray-50">
            <Navbar />
            <Routes>
                <Route path="/" element={<HomePage />} />
                <Route path="/login" element={<Login />} />
                <Route path="/signup" element={<Signup />} />
                <Route path="/turfs" element={<TurfsPage />} />
                <Route path="/matches" element={<MatchesPage />} />
                <Route path="/matches/create" element={<CreateMatchPage />} />
                <Route path="/matches/:id" element={<MatchDetailPage />} />
                <Route
                    path="/my-matches"
                    element={
                        <ProtectedRoute>
                            <MyMatchesPage />
                        </ProtectedRoute>
                    }
                />
                <Route
                    path="/profile"
                    element={
                        <ProtectedRoute>
                            <ProfilePage />
                        </ProtectedRoute>
                    }
                />
            </Routes>
        </div>
    );
}

export default App;

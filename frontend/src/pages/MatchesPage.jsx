import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import api from '../services/api';

export default function MatchesPage() {
    const navigate = useNavigate();
    const [matches, setMatches] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        fetchMatches();
    }, []);

    const fetchMatches = async () => {
        try {
            setLoading(true);
            const response = await api.get('/matches/');
            // API returns paginated response: {count, next, previous, results}
            setMatches(response.data.results || []);
            setError(null);
        } catch (err) {
            console.error('Error fetching matches:', err);
            setError('Failed to load matches. Please try again later.');
        } finally {
            setLoading(false);
        }
    };

    const formatDate = (dateString) => {
        const date = new Date(dateString);
        return date.toLocaleDateString('en-US', {
            weekday: 'short',
            year: 'numeric',
            month: 'short',
            day: 'numeric'
        });
    };

    const formatTime = (timeString) => {
        const time = new Date(`2000-01-01T${timeString}`);
        return time.toLocaleTimeString('en-US', {
            hour: '2-digit',
            minute: '2-digit'
        });
    };

    if (loading) {
        return (
            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
                <h1 className="text-3xl font-bold text-gray-900 mb-6">Available Matches</h1>
                <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                    <div className="bg-white rounded-lg shadow-md p-6">
                        <p className="text-gray-500">Loading matches...</p>
                    </div>
                </div>
            </div>
        );
    }

    if (error) {
        return (
            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
                <h1 className="text-3xl font-bold text-gray-900 mb-6">Available Matches</h1>
                <div className="bg-red-50 border border-red-200 rounded-lg p-4">
                    <p className="text-red-800">{error}</p>
                    <button
                        onClick={fetchMatches}
                        className="mt-2 px-4 py-2 bg-red-600 text-white rounded hover:bg-red-700"
                    >
                        Retry
                    </button>
                </div>
            </div>
        );
    }

    return (
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
            <div className="flex justify-between items-center mb-6">
                <h1 className="text-3xl font-bold text-gray-900">Available Matches</h1>
                <button
                    onClick={() => navigate('/matches/create')}
                    className="bg-primary-600 text-white px-4 py-2 rounded hover:bg-primary-700"
                >
                    Create Match
                </button>
            </div>

            {matches.length === 0 ? (
                <div className="bg-gray-50 rounded-lg p-8 text-center">
                    <p className="text-gray-500 text-lg">No matches available at the moment.</p>
                    <p className="text-gray-400 mt-2">Be the first to create one!</p>
                </div>
            ) : (
                <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                    {matches.map((match) => (
                        <div key={match.id} className="bg-white rounded-lg shadow-md p-6 hover:shadow-lg transition-shadow">
                            <div className="flex justify-between items-start mb-4">
                                <div>
                                    <h3 className="text-xl font-semibold text-gray-900">{match.title || 'Football Match'}</h3>
                                    <p className="text-sm text-gray-500 mt-1">
                                        Created by {match.organizer?.username || 'Unknown'}
                                    </p>
                                </div>
                                <span className={`px-3 py-1 rounded-full text-sm font-medium ${match.status === 'open' ? 'bg-green-100 text-green-800' :
                                    match.status === 'full' ? 'bg-yellow-100 text-yellow-800' :
                                        'bg-gray-100 text-gray-800'
                                    }`}>
                                    {match.status}
                                </span>
                            </div>

                            <div className="space-y-2 mb-4">
                                <div className="flex items-center text-gray-600">
                                    <span className="mr-2">📅</span>
                                    <span>{formatDate(match.date)}</span>
                                </div>
                                <div className="flex items-center text-gray-600">
                                    <span className="mr-2">🕐</span>
                                    <span>{formatTime(match.start_time)} - {formatTime(match.end_time)}</span>
                                </div>
                                <div className="flex items-center text-gray-600">
                                    <span className="mr-2">📍</span>
                                    <span>{match.turf?.name || 'TBD'}</span>
                                </div>
                                <div className="flex items-center text-gray-600">
                                    <span className="mr-2">👥</span>
                                    <span>{match.current_players || 0} / {match.max_players} players</span>
                                </div>
                            </div>

                            {match.description && (
                                <p className="text-gray-700 mb-4 text-sm">{match.description}</p>
                            )}

                            <div className="flex gap-2">
                                <button
                                    onClick={() => navigate(`/matches/${match.id}`)}
                                    className="flex-1 bg-primary-600 text-white py-2 px-4 rounded hover:bg-primary-700 transition-colors"
                                >
                                    View Details
                                </button>
                            </div>
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
}

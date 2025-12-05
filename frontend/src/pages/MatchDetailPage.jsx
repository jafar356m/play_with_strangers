import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { useSelector } from 'react-redux';
import api from '../services/api';

export default function MatchDetailPage() {
    const { id } = useParams();
    const navigate = useNavigate();
    const { isAuthenticated, user } = useSelector((state) => state.auth);

    const [match, setMatch] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);
    const [actionLoading, setActionLoading] = useState(false);

    useEffect(() => {
        fetchMatchDetails();
    }, [id]);

    const fetchMatchDetails = async () => {
        try {
            setLoading(true);
            const response = await api.get(`/matches/${id}/`);
            setMatch(response.data);
            setError(null);
        } catch (err) {
            console.error('Error fetching match details:', err);
            setError('Failed to load match details.');
        } finally {
            setLoading(false);
        }
    };

    const handleJoinMatch = async () => {
        if (!isAuthenticated) {
            navigate('/login');
            return;
        }

        setActionLoading(true);
        try {
            await api.post(`/matches/${id}/join/`, {});
            // Refresh match details
            await fetchMatchDetails();
        } catch (err) {
            console.error('Error joining match:', err);
            alert(err.response?.data?.error || 'Failed to join match');
        } finally {
            setActionLoading(false);
        }
    };

    const handleLeaveMatch = async () => {
        if (!isAuthenticated) {
            return;
        }

        if (!confirm('Are you sure you want to leave this match?')) {
            return;
        }

        setActionLoading(true);
        try {
            await api.post(`/matches/${id}/leave/`, {});
            // Refresh match details
            await fetchMatchDetails();
        } catch (err) {
            console.error('Error leaving match:', err);
            alert(err.response?.data?.error || 'Failed to leave match');
        } finally {
            setActionLoading(false);
        }
    };

    const formatDate = (dateString) => {
        const date = new Date(dateString);
        return date.toLocaleDateString('en-US', {
            weekday: 'long',
            year: 'numeric',
            month: 'long',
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

    const isUserInMatch = () => {
        if (!match || !user) return false;
        return match.players?.some(player => player.id === user.id);
    };

    const isHost = () => {
        if (!match || !user) return false;
        return match.host?.id === user.id;
    };

    if (loading) {
        return (
            <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
                <div className="bg-white rounded-lg shadow-md p-6">
                    <p className="text-gray-500">Loading match details...</p>
                </div>
            </div>
        );
    }

    if (error || !match) {
        return (
            <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
                <div className="bg-red-50 border border-red-200 rounded-lg p-6">
                    <p className="text-red-800">{error || 'Match not found'}</p>
                    <button
                        onClick={() => navigate('/matches')}
                        className="mt-4 text-primary-600 hover:text-primary-700"
                    >
                        ← Back to Matches
                    </button>
                </div>
            </div>
        );
    }

    return (
        <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
            {/* Back Button */}
            <div className="mb-6">
                <button
                    onClick={() => navigate('/matches')}
                    className="text-primary-600 hover:text-primary-700 flex items-center"
                >
                    ← Back to Matches
                </button>
            </div>

            {/* Match Header */}
            <div className="bg-white rounded-lg shadow-md p-6 mb-6">
                <div className="flex justify-between items-start mb-4">
                    <div>
                        <h1 className="text-3xl font-bold text-gray-900 mb-2">
                            {match.match_type} Match
                        </h1>
                        <p className="text-gray-600">
                            Organized by {match.host?.username || 'Unknown'}
                        </p>
                    </div>
                    <span className={`px-4 py-2 rounded-full text-sm font-medium ${match.status === 'open' ? 'bg-green-100 text-green-800' :
                            match.status === 'full' ? 'bg-yellow-100 text-yellow-800' :
                                match.status === 'completed' ? 'bg-blue-100 text-blue-800' :
                                    'bg-gray-100 text-gray-800'
                        }`}>
                        {match.status?.toUpperCase()}
                    </span>
                </div>

                {/* Match Details Grid */}
                <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
                    <div className="space-y-4">
                        <div>
                            <h3 className="text-sm font-medium text-gray-500 mb-1">Date & Time</h3>
                            <p className="text-lg text-gray-900">📅 {formatDate(match.date)}</p>
                            <p className="text-lg text-gray-900">🕐 {formatTime(match.start_time)} - {formatTime(match.end_time)}</p>
                        </div>

                        <div>
                            <h3 className="text-sm font-medium text-gray-500 mb-1">Location</h3>
                            <p className="text-lg text-gray-900">📍 {match.turf?.name || 'TBD'}</p>
                            {match.turf && (
                                <p className="text-gray-600">{match.turf.city}, {match.turf.state}</p>
                            )}
                        </div>
                    </div>

                    <div className="space-y-4">
                        <div>
                            <h3 className="text-sm font-medium text-gray-500 mb-1">Players</h3>
                            <p className="text-lg text-gray-900">
                                👥 {match.current_players || 0} / {match.max_players} players
                            </p>
                            <div className="w-full bg-gray-200 rounded-full h-2 mt-2">
                                <div
                                    className="bg-primary-600 h-2 rounded-full"
                                    style={{ width: `${((match.current_players || 0) / match.max_players) * 100}%` }}
                                />
                            </div>
                        </div>

                        {match.cost_per_player && (
                            <div>
                                <h3 className="text-sm font-medium text-gray-500 mb-1">Cost</h3>
                                <p className="text-lg text-gray-900">💰 ₹{match.cost_per_player} per player</p>
                            </div>
                        )}
                    </div>
                </div>

                {/* Description */}
                {match.description && (
                    <div className="border-t pt-4">
                        <h3 className="text-sm font-medium text-gray-500 mb-2">Description</h3>
                        <p className="text-gray-700">{match.description}</p>
                    </div>
                )}

                {/* Action Buttons */}
                <div className="border-t pt-6 mt-6">
                    {isAuthenticated ? (
                        <div className="flex gap-4">
                            {!isUserInMatch() && match.status === 'open' && (
                                <button
                                    onClick={handleJoinMatch}
                                    disabled={actionLoading}
                                    className="flex-1 bg-primary-600 text-white py-3 px-6 rounded-md hover:bg-primary-700 disabled:bg-gray-400 font-medium"
                                >
                                    {actionLoading ? 'Joining...' : 'Join Match'}
                                </button>
                            )}
                            {isUserInMatch() && !isHost() && (
                                <button
                                    onClick={handleLeaveMatch}
                                    disabled={actionLoading}
                                    className="flex-1 bg-red-600 text-white py-3 px-6 rounded-md hover:bg-red-700 disabled:bg-gray-400 font-medium"
                                >
                                    {actionLoading ? 'Leaving...' : 'Leave Match'}
                                </button>
                            )}
                            {isUserInMatch() && (
                                <div className="flex-1 bg-green-50 border border-green-200 rounded-md py-3 px-6 text-center">
                                    <p className="text-green-800 font-medium">✓ You're in this match!</p>
                                </div>
                            )}
                        </div>
                    ) : (
                        <div className="bg-yellow-50 border border-yellow-200 rounded-md p-4 text-center">
                            <p className="text-gray-700 mb-3">Login to join this match</p>
                            <button
                                onClick={() => navigate('/login')}
                                className="bg-primary-600 text-white px-6 py-2 rounded hover:bg-primary-700"
                            >
                                Go to Login
                            </button>
                        </div>
                    )}
                </div>
            </div>

            {/* Players List */}
            {match.players && match.players.length > 0 && (
                <div className="bg-white rounded-lg shadow-md p-6">
                    <h2 className="text-xl font-bold text-gray-900 mb-4">
                        Players ({match.players.length})
                    </h2>
                    <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-4">
                        {match.players.map((player, index) => (
                            <div key={player.id || index} className="flex items-center space-x-3 p-3 bg-gray-50 rounded-lg">
                                <div className="w-10 h-10 bg-primary-600 rounded-full flex items-center justify-center text-white font-bold">
                                    {player.username?.charAt(0).toUpperCase() || '?'}
                                </div>
                                <div>
                                    <p className="font-medium text-gray-900">{player.username}</p>
                                    {player.id === match.host?.id && (
                                        <span className="text-xs text-primary-600">Host</span>
                                    )}
                                </div>
                            </div>
                        ))}
                    </div>
                </div>
            )}
        </div>
    );
}

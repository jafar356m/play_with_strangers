import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useSelector } from 'react-redux';
import api from '../services/api';

export default function CreateMatchPage() {
    const navigate = useNavigate();
    const { isAuthenticated } = useSelector((state) => state.auth);

    const [turfs, setTurfs] = useState([]);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);
    const [formData, setFormData] = useState({
        turf: '',
        date: '',
        start_time: '',
        end_time: '',
        max_players: 10,
        match_type: '5v5',
        description: '',
        cost_per_player: ''
    });

    useEffect(() => {
        fetchTurfs();
    }, []);

    const fetchTurfs = async () => {
        try {
            const response = await api.get('/turfs/');
            setTurfs(response.data.results || []);
        } catch (err) {
            console.error('Error fetching turfs:', err);
        }
    };

    const handleChange = (e) => {
        const { name, value } = e.target;
        setFormData(prev => ({
            ...prev,
            [name]: value
        }));
    };

    const handleSubmit = async (e) => {
        e.preventDefault();
        setLoading(true);
        setError(null);

        try {
            const response = await api.post('/matches/create/', formData);
            // Redirect to match detail page
            navigate(`/matches/${response.data.id}`);
        } catch (err) {
            console.error('Error creating match:', err);

            // Check for authentication error
            if (err.response?.status === 401) {
                setError('You must be logged in to create a match. Please login first.');
            } else if (err.response?.data) {
                // Show backend validation errors
                const errorMessage = typeof err.response.data === 'string'
                    ? err.response.data
                    : err.response.data.error || err.response.data.detail || JSON.stringify(err.response.data);
                setError(errorMessage);
            } else {
                setError('Failed to create match. Please try again.');
            }
        } finally {
            setLoading(false);
        }
    };

    // Redirect to login if not authenticated
    if (!isAuthenticated) {
        return (
            <div className="max-w-2xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
                <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-6 text-center">
                    <h2 className="text-xl font-semibold text-gray-900 mb-2">Login Required</h2>
                    <p className="text-gray-600 mb-4">You need to be logged in to create a match.</p>
                    <button
                        onClick={() => navigate('/login')}
                        className="bg-primary-600 text-white px-6 py-2 rounded hover:bg-primary-700"
                    >
                        Go to Login
                    </button>
                </div>
            </div>
        );
    }

    return (
        <div className="max-w-2xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
            <div className="mb-6">
                <button
                    onClick={() => navigate('/matches')}
                    className="text-primary-600 hover:text-primary-700 flex items-center"
                >
                    ← Back to Matches
                </button>
            </div>

            <div className="bg-white rounded-lg shadow-md p-6">
                <h1 className="text-3xl font-bold text-gray-900 mb-6">Create New Match</h1>

                {error && (
                    <div className="bg-red-50 border border-red-200 rounded-lg p-4 mb-6">
                        <p className="text-red-800 mb-2">{error}</p>
                        {error.includes('logged in') && (
                            <button
                                onClick={() => navigate('/login')}
                                className="mt-2 bg-primary-600 text-white px-4 py-2 rounded hover:bg-primary-700"
                            >
                                Go to Login
                            </button>
                        )}
                    </div>
                )}

                <form onSubmit={handleSubmit} className="space-y-6">
                    {/* Turf Selection */}
                    <div>
                        <label htmlFor="turf" className="block text-sm font-medium text-gray-700 mb-2">
                            Select Turf *
                        </label>
                        <select
                            id="turf"
                            name="turf"
                            value={formData.turf}
                            onChange={handleChange}
                            required
                            className="w-full px-4 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
                        >
                            <option value="">Choose a turf...</option>
                            {turfs.map(turf => (
                                <option key={turf.id} value={turf.id}>
                                    {turf.name} - {turf.city} (₹{turf.price_per_hour}/hr)
                                </option>
                            ))}
                        </select>
                    </div>

                    {/* Date */}
                    <div>
                        <label htmlFor="date" className="block text-sm font-medium text-gray-700 mb-2">
                            Match Date *
                        </label>
                        <input
                            type="date"
                            id="date"
                            name="date"
                            value={formData.date}
                            onChange={handleChange}
                            min={new Date().toISOString().split('T')[0]}
                            required
                            className="w-full px-4 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
                        />
                    </div>

                    {/* Time */}
                    <div className="grid grid-cols-2 gap-4">
                        <div>
                            <label htmlFor="start_time" className="block text-sm font-medium text-gray-700 mb-2">
                                Start Time *
                            </label>
                            <input
                                type="time"
                                id="start_time"
                                name="start_time"
                                value={formData.start_time}
                                onChange={handleChange}
                                required
                                className="w-full px-4 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
                            />
                        </div>
                        <div>
                            <label htmlFor="end_time" className="block text-sm font-medium text-gray-700 mb-2">
                                End Time *
                            </label>
                            <input
                                type="time"
                                id="end_time"
                                name="end_time"
                                value={formData.end_time}
                                onChange={handleChange}
                                required
                                className="w-full px-4 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
                            />
                        </div>
                    </div>

                    {/* Match Type */}
                    <div>
                        <label htmlFor="match_type" className="block text-sm font-medium text-gray-700 mb-2">
                            Match Type *
                        </label>
                        <select
                            id="match_type"
                            name="match_type"
                            value={formData.match_type}
                            onChange={handleChange}
                            required
                            className="w-full px-4 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
                        >
                            <option value="5v5">5v5</option>
                            <option value="6v6">6v6</option>
                            <option value="7v7">7v7</option>
                            <option value="11v11">11v11</option>
                        </select>
                    </div>

                    {/* Max Players */}
                    <div>
                        <label htmlFor="max_players" className="block text-sm font-medium text-gray-700 mb-2">
                            Maximum Players *
                        </label>
                        <input
                            type="number"
                            id="max_players"
                            name="max_players"
                            value={formData.max_players}
                            onChange={handleChange}
                            min="2"
                            max="22"
                            required
                            className="w-full px-4 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
                        />
                    </div>

                    {/* Cost Per Player */}
                    <div>
                        <label htmlFor="cost_per_player" className="block text-sm font-medium text-gray-700 mb-2">
                            Cost Per Player (₹)
                        </label>
                        <input
                            type="number"
                            id="cost_per_player"
                            name="cost_per_player"
                            value={formData.cost_per_player}
                            onChange={handleChange}
                            min="0"
                            step="0.01"
                            placeholder="Leave empty to calculate from turf cost"
                            className="w-full px-4 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
                        />
                    </div>

                    {/* Description */}
                    <div>
                        <label htmlFor="description" className="block text-sm font-medium text-gray-700 mb-2">
                            Description
                        </label>
                        <textarea
                            id="description"
                            name="description"
                            value={formData.description}
                            onChange={handleChange}
                            rows="4"
                            placeholder="Add any additional details about the match..."
                            className="w-full px-4 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
                        />
                    </div>

                    {/* Submit Button */}
                    <div className="flex gap-4">
                        <button
                            type="submit"
                            disabled={loading}
                            className="flex-1 bg-primary-600 text-white py-3 px-6 rounded-md hover:bg-primary-700 disabled:bg-gray-400 disabled:cursor-not-allowed font-medium"
                        >
                            {loading ? 'Creating Match...' : 'Create Match'}
                        </button>
                        <button
                            type="button"
                            onClick={() => navigate('/matches')}
                            className="px-6 py-3 border border-gray-300 rounded-md hover:bg-gray-50"
                        >
                            Cancel
                        </button>
                    </div>
                </form>
            </div>
        </div>
    );
}

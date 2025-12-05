import { useState, useEffect } from 'react';
import api from '../services/api';

export default function TurfsPage() {
    const [turfs, setTurfs] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        fetchTurfs();
    }, []);

    const fetchTurfs = async () => {
        try {
            setLoading(true);
            const response = await api.get('/turfs/');
            // API returns paginated response: {count, next, previous, results}
            setTurfs(response.data.results || []);
            setError(null);
        } catch (err) {
            console.error('Error fetching turfs:', err);
            setError('Failed to load turfs. Please try again later.');
        } finally {
            setLoading(false);
        }
    };

    if (loading) {
        return (
            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
                <h1 className="text-3xl font-bold text-gray-900 mb-6">Available Turfs</h1>
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                    <div className="bg-white rounded-lg shadow-md p-6">
                        <p className="text-gray-500">Loading turfs...</p>
                    </div>
                </div>
            </div>
        );
    }

    if (error) {
        return (
            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
                <h1 className="text-3xl font-bold text-gray-900 mb-6">Available Turfs</h1>
                <div className="bg-red-50 border border-red-200 rounded-lg p-4">
                    <p className="text-red-800">{error}</p>
                    <button
                        onClick={fetchTurfs}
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
            <h1 className="text-3xl font-bold text-gray-900 mb-6">Available Turfs</h1>

            {turfs.length === 0 ? (
                <div className="bg-gray-50 rounded-lg p-8 text-center">
                    <p className="text-gray-500 text-lg">No turfs available at the moment.</p>
                </div>
            ) : (
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                    {turfs.map((turf) => (
                        <div key={turf.id} className="bg-white rounded-lg shadow-md overflow-hidden hover:shadow-lg transition-shadow">
                            {turf.cover_image && (
                                <img
                                    src={turf.cover_image}
                                    alt={turf.name}
                                    className="w-full h-48 object-cover"
                                />
                            )}
                            <div className="p-6">
                                <h3 className="text-xl font-semibold text-gray-900 mb-2">{turf.name}</h3>
                                <p className="text-gray-600 mb-2">📍 {turf.city}, {turf.state}</p>
                                <p className="text-gray-700 mb-4">{turf.description}</p>

                                <div className="space-y-2">
                                    <div className="flex justify-between items-center">
                                        <span className="text-sm text-gray-500">Price per hour:</span>
                                        <span className="text-lg font-bold text-primary-600">₹{turf.price_per_hour}</span>
                                    </div>

                                    <div className="flex justify-between items-center text-sm">
                                        <span className="text-gray-500">Type:</span>
                                        <span className="text-gray-700 capitalize">{turf.turf_type}</span>
                                    </div>

                                    <div className="flex justify-between items-center text-sm">
                                        <span className="text-gray-500">Size:</span>
                                        <span className="text-gray-700">{turf.size}</span>
                                    </div>

                                    {turf.amenities && Array.isArray(turf.amenities) && turf.amenities.length > 0 && (
                                        <div className="pt-2 border-t">
                                            <p className="text-sm text-gray-500 mb-1">Amenities:</p>
                                            <div className="flex flex-wrap gap-1">
                                                {turf.amenities.map((amenity, idx) => (
                                                    <span
                                                        key={idx}
                                                        className="text-xs bg-primary-100 text-primary-800 px-2 py-1 rounded"
                                                    >
                                                        {amenity}
                                                    </span>
                                                ))}
                                            </div>
                                        </div>
                                    )}
                                </div>

                                <button className="mt-4 w-full bg-primary-600 text-white py-2 px-4 rounded hover:bg-primary-700 transition-colors">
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

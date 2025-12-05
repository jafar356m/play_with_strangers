import { Link } from 'react-router-dom';

export default function HomePage() {
    return (
        <div className="bg-white">
            {/* Hero Section */}
            <div className="relative bg-gradient-to-r from-primary-600 to-primary-800 overflow-hidden">
                <div className="max-w-7xl mx-auto">
                    <div className="relative z-10 pb-8 sm:pb-16 md:pb-20 lg:pb-28 xl:pb-32">
                        <main className="mt-10 mx-auto max-w-7xl px-4 sm:mt-12 sm:px-6 md:mt-16 lg:mt-20 lg:px-8 xl:mt-28">
                            <div className="text-center">
                                <h1 className="text-4xl tracking-tight font-extrabold text-white sm:text-5xl md:text-6xl">
                                    <span className="block">Play Football</span>
                                    <span className="block text-primary-200">With Strangers</span>
                                </h1>
                                <p className="mt-3 max-w-md mx-auto text-base text-primary-100 sm:text-lg md:mt-5 md:text-xl md:max-w-3xl">
                                    Find matches, book turfs, and connect with players in your area. Never play alone again!
                                </p>
                                <div className="mt-5 max-w-md mx-auto sm:flex sm:justify-center md:mt-8">
                                    <div className="rounded-md shadow">
                                        <Link
                                            to="/matches"
                                            className="w-full flex items-center justify-center px-8 py-3 border border-transparent text-base font-medium rounded-md text-primary-700 bg-white hover:bg-gray-50 md:py-4 md:text-lg md:px-10"
                                        >
                                            Find Matches
                                        </Link>
                                    </div>
                                    <div className="mt-3 rounded-md shadow sm:mt-0 sm:ml-3">
                                        <Link
                                            to="/turfs"
                                            className="w-full flex items-center justify-center px-8 py-3 border border-transparent text-base font-medium rounded-md text-white bg-primary-500 hover:bg-primary-400 md:py-4 md:text-lg md:px-10"
                                        >
                                            Browse Turfs
                                        </Link>
                                    </div>
                                </div>
                            </div>
                        </main>
                    </div>
                </div>
            </div>

            {/* Features Section */}
            <div className="py-12 bg-gray-50">
                <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                    <div className="text-center">
                        <h2 className="text-3xl font-extrabold text-gray-900 sm:text-4xl">
                            How It Works
                        </h2>
                    </div>

                    <div className="mt-10">
                        <div className="grid grid-cols-1 gap-10 sm:grid-cols-2 lg:grid-cols-3">
                            <div className="text-center">
                                <div className="flex items-center justify-center h-12 w-12 rounded-md bg-primary-500 text-white mx-auto text-2xl">
                                    🔍
                                </div>
                                <h3 className="mt-4 text-lg font-medium text-gray-900">Find Matches</h3>
                                <p className="mt-2 text-base text-gray-500">
                                    Browse available matches or create your own. Filter by location, time, and skill level.
                                </p>
                            </div>

                            <div className="text-center">
                                <div className="flex items-center justify-center h-12 w-12 rounded-md bg-primary-500 text-white mx-auto text-2xl">
                                    ⚽
                                </div>
                                <h3 className="mt-4 text-lg font-medium text-gray-900">Book Turf</h3>
                                <p className="mt-2 text-base text-gray-500">
                                    Select from verified turfs with photos, amenities, and real-time availability.
                                </p>
                            </div>

                            <div className="text-center">
                                <div className="flex items-center justify-center h-12 w-12 rounded-md bg-primary-500 text-white mx-auto text-2xl">
                                    👥
                                </div>
                                <h3 className="mt-4 text-lg font-medium text-gray-900">Play Together</h3>
                                <p className="mt-2 text-base text-gray-500">
                                    Join matches, chat with teammates, and enjoy the beautiful game!
                                </p>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    );
}

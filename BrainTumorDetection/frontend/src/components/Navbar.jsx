import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import { Activity, Brain, BarChart2 } from 'lucide-react';

const Navbar = () => {
    const location = useLocation();

    const isActive = (path) => location.pathname === path ? "text-medical-600 bg-medical-50" : "text-gray-600 hover:text-medical-600";

    return (
        <nav className="bg-white border-b border-gray-200 sticky top-0 z-50">
            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                <div className="flex justify-between h-16">
                    <div className="flex">
                        <Link to="/" className="flex-shrink-0 flex items-center gap-2">
                            <Brain className="h-8 w-8 text-medical-600" />
                            <span className="font-bold text-xl text-gray-900">NeuroScan AI</span>
                        </Link>
                    </div>
                    <div className="flex space-x-8 items-center">
                        <Link to="/" className={`px-3 py-2 rounded-md text-sm font-medium transition-colors ${isActive('/')}`}>
                            Home
                        </Link>
                        <Link to="/predict" className={`px-3 py-2 rounded-md text-sm font-medium transition-colors ${isActive('/predict')}`}>
                            Tumor Detection
                        </Link>
                        <Link to="/metrics" className={`px-3 py-2 rounded-md text-sm font-medium transition-colors ${isActive('/metrics')}`}>
                            Model Performance
                        </Link>
                    </div>
                </div>
            </div>
        </nav>
    );
};

export default Navbar;

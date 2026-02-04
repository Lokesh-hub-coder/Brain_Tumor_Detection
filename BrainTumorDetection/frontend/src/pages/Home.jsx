import React from 'react';
import { ArrowRight, Activity, ShieldCheck, Zap } from 'lucide-react';
import { Link } from 'react-router-dom';

const Home = () => {
    return (
        <div className="bg-white">
            {/* Hero Section */}
            <div className="relative overflow-hidden">
                <div className="max-w-7xl mx-auto">
                    <div className="relative z-10 pb-8 bg-white sm:pb-16 md:pb-20 lg:max-w-2xl lg:w-full lg:pb-28 xl:pb-32">
                        <main className="mt-10 mx-auto max-w-7xl px-4 sm:mt-12 sm:px-6 md:mt-16 lg:mt-20 lg:px-8 xl:mt-28">
                            <div className="sm:text-center lg:text-left">
                                <h1 className="text-4xl tracking-tight font-extrabold text-gray-900 sm:text-5xl md:text-6xl">
                                    <span className="block xl:inline">AI-Powered</span>{' '}
                                    <span className="block text-medical-600 xl:inline">Brain Tumor Detection</span>
                                </h1>
                                <p className="mt-3 text-base text-gray-500 sm:mt-5 sm:text-lg sm:max-w-xl sm:mx-auto md:mt-5 md:text-xl lg:mx-0">
                                    Leveraging advanced Deep Learning to assist medical professionals in early and accurate diagnosis of brain tumors from MRI scans. Fast, reliable, and secure.
                                </p>
                                <div className="mt-5 sm:mt-8 sm:flex sm:justify-center lg:justify-start">
                                    <div className="rounded-md shadow">
                                        <Link
                                            to="/predict"
                                            className="w-full flex items-center justify-center px-8 py-3 border border-transparent text-base font-medium rounded-md text-white bg-medical-600 hover:bg-medical-700 md:py-4 md:text-lg transition-all"
                                        >
                                            Start Analysis
                                            <ArrowRight className="ml-2 h-5 w-5" />
                                        </Link>
                                    </div>
                                    <div className="mt-3 sm:mt-0 sm:ml-3">
                                        <Link
                                            to="/metrics"
                                            className="w-full flex items-center justify-center px-8 py-3 border border-transparent text-base font-medium rounded-md text-medical-700 bg-medical-100 hover:bg-medical-200 md:py-4 md:text-lg transition-all"
                                        >
                                            View Performance
                                        </Link>
                                    </div>
                                </div>
                            </div>
                        </main>
                    </div>
                </div>
                <div className="lg:absolute lg:inset-y-0 lg:right-0 lg:w-1/2 bg-gray-50 flex items-center justify-center">
                    {/* Placeholder for a nice medical illustration or 3D brain model */}
                    <div className="p-10">
                        <div className="h-96 w-96 bg-medical-100 rounded-full blur-3xl opacity-50 absolute top-1/2 right-1/2 transform translate-x-1/2 -translate-y-1/2"></div>
                        <img
                            src="https://images.unsplash.com/photo-1559757175-5700dde675bc?ixlib=rb-1.2.1&auto=format&fit=crop&w=800&q=80"
                            alt="Medical Analyze"
                            className="relative rounded-lg shadow-2xl object-cover h-96 w-full"
                        />
                    </div>
                </div>
            </div>

            {/* Feature Section */}
            <div className="py-24 bg-gray-50">
                <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
                    <div className="lg:text-center">
                        <h2 className="text-base text-medical-600 font-semibold tracking-wide uppercase">Features</h2>
                        <p className="mt-2 text-3xl leading-8 font-extrabold tracking-tight text-gray-900 sm:text-4xl">
                            Precision Medicine meets Artificial Intelligence
                        </p>
                    </div>

                    <div className="mt-10">
                        <dl className="space-y-10 md:space-y-0 md:grid md:grid-cols-3 md:gap-x-8 md:gap-y-10">
                            <div className="relative">
                                <dt>
                                    <div className="absolute flex items-center justify-center h-12 w-12 rounded-md bg-medical-500 text-white">
                                        <Zap className="h-6 w-6" aria-hidden="true" />
                                    </div>
                                    <p className="ml-16 text-lg leading-6 font-medium text-gray-900">Instant Results</p>
                                </dt>
                                <dd className="mt-2 ml-16 text-base text-gray-500">
                                    Get diagnostic insights in seconds. Our optimized model runs inference in near real-time.
                                </dd>
                            </div>

                            <div className="relative">
                                <dt>
                                    <div className="absolute flex items-center justify-center h-12 w-12 rounded-md bg-medical-500 text-white">
                                        <ShieldCheck className="h-6 w-6" aria-hidden="true" />
                                    </div>
                                    <p className="ml-16 text-lg leading-6 font-medium text-gray-900">High Accuracy</p>
                                </dt>
                                <dd className="mt-2 ml-16 text-base text-gray-500">
                                    Trained on thousands of MRI scans to ensure reliable tumor detection with high sensitivity.
                                </dd>
                            </div>

                            <div className="relative">
                                <dt>
                                    <div className="absolute flex items-center justify-center h-12 w-12 rounded-md bg-medical-500 text-white">
                                        <Activity className="h-6 w-6" aria-hidden="true" />
                                    </div>
                                    <p className="ml-16 text-lg leading-6 font-medium text-gray-900">Performance Metrics</p>
                                </dt>
                                <dd className="mt-2 ml-16 text-base text-gray-500">
                                    Transparent model evaluation with detailed accuracy, loss, and confusion matrix visualizations.
                                </dd>
                            </div>
                        </dl>
                    </div>
                </div>
            </div>
        </div>
    );
};

export default Home;

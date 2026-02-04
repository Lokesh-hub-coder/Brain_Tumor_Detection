import React, { useEffect, useState } from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, BarChart, Bar } from 'recharts';
import { getMetrics } from '../utils/api';
import { Loader, AlertTriangle } from 'lucide-react';

const Metrics = () => {
    const [metrics, setMetrics] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        const fetchMetrics = async () => {
            try {
                const data = await getMetrics();
                // Transform history object { accuracy: [], val_accuracy: [] } into array of objects for Recharts
                const epochs = Object.keys(data)[0] ? data[Object.keys(data)[0]].length : 0;
                const chartData = Array.from({ length: epochs }, (_, i) => ({
                    epoch: i + 1,
                    accuracy: data.accuracy[i],
                    val_accuracy: data.val_accuracy[i],
                    loss: data.loss[i],
                    val_loss: data.val_loss[i],
                }));
                setMetrics(chartData);
            } catch (err) {
                console.error(err);
                setError("Could not load metrics. Ensure the model has been trained.");
            } finally {
                setLoading(false);
            }
        };

        fetchMetrics();
    }, []);

    if (loading) {
        return (
            <div className="flex h-screen items-center justify-center">
                <Loader className="animate-spin text-medical-600 h-10 w-10" />
            </div>
        );
    }

    if (error) {
        return (
            <div className="max-w-7xl mx-auto px-4 py-12 text-center">
                <div className="inline-flex items-center justify-center p-4 bg-yellow-50 text-yellow-800 rounded-full mb-4">
                    <AlertTriangle className="h-8 w-8" />
                </div>
                <h2 className="text-2xl font-bold text-gray-900">Metrics Unavailable</h2>
                <p className="mt-2 text-gray-600">{error}</p>
                <p className="text-sm text-gray-400 mt-4">Please run the training script on the backend first.</p>
            </div>
        );
    }

    return (
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
            <div className="md:flex md:items-center md:justify-between mb-8">
                <div>
                    <h1 className="text-3xl font-extrabold text-gray-900">Model Performance</h1>
                    <p className="mt-2 text-gray-500">Visualization of training history and accuracy metrics.</p>
                </div>
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
                {/* Accuracy Chart */}
                <div className="bg-white p-6 rounded-xl shadow-lg border border-gray-100">
                    <h3 className="text-lg font-bold text-gray-900 mb-4">Training & Validation Accuracy</h3>
                    <div className="h-80">
                        <ResponsiveContainer width="100%" height="100%">
                            <LineChart data={metrics}>
                                <CartesianGrid strokeDasharray="3 3" />
                                <XAxis dataKey="epoch" label={{ value: 'Epoch', position: 'insideBottomRight', offset: -5 }} />
                                <YAxis domain={[0, 1]} />
                                <Tooltip />
                                <Legend />
                                <Line type="monotone" dataKey="accuracy" stroke="#0ea5e9" name="Train Accuracy" strokeWidth={2} />
                                <Line type="monotone" dataKey="val_accuracy" stroke="#0284c7" name="Val Accuracy" strokeWidth={2} />
                            </LineChart>
                        </ResponsiveContainer>
                    </div>
                </div>

                {/* Loss Chart */}
                <div className="bg-white p-6 rounded-xl shadow-lg border border-gray-100">
                    <h3 className="text-lg font-bold text-gray-900 mb-4">Training & Validation Loss</h3>
                    <div className="h-80">
                        <ResponsiveContainer width="100%" height="100%">
                            <LineChart data={metrics}>
                                <CartesianGrid strokeDasharray="3 3" />
                                <XAxis dataKey="epoch" label={{ value: 'Epoch', position: 'insideBottomRight', offset: -5 }} />
                                <YAxis />
                                <Tooltip />
                                <Legend />
                                <Line type="monotone" dataKey="loss" stroke="#ef4444" name="Train Loss" strokeWidth={2} />
                                <Line type="monotone" dataKey="val_loss" stroke="#b91c1c" name="Val Loss" strokeWidth={2} />
                            </LineChart>
                        </ResponsiveContainer>
                    </div>
                </div>
            </div>
        </div>
    );
};

export default Metrics;

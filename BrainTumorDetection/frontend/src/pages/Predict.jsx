import React, { useState } from 'react';
import { Upload, FileText, CheckCircle, XCircle, AlertCircle, Loader } from 'lucide-react';
import { predictImage } from '../utils/api';

const Predict = () => {
    const [file, setFile] = useState(null);
    const [preview, setPreview] = useState(null);
    const [loading, setLoading] = useState(false);
    const [result, setResult] = useState(null);
    const [error, setError] = useState(null);

    const handleFileChange = (e) => {
        const selectedFile = e.target.files[0];
        if (selectedFile) {
            setFile(selectedFile);
            setPreview(URL.createObjectURL(selectedFile));
            setResult(null);
            setError(null);
        }
    };

    const handlePredict = async () => {
        if (!file) return;

        setLoading(true);
        setError(null);
        try {
            const data = await predictImage(file);
            setResult(data);
        } catch (err) {
            setError("Failed to process image. Ensure Backend is running.");
            console.error(err);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
            <div className="text-center mb-12">
                <h1 className="text-3xl font-extrabold text-gray-900">Tumor Detection Analysis</h1>
                <p className="mt-4 text-xl text-gray-500">Upload an MRI scan to generate a diagnostic report.</p>
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-2 gap-12">
                {/* Upload Section */}
                <div className="bg-white p-8 rounded-xl shadow-lg border border-gray-100">
                    <div className="mb-6">
                        <h3 className="text-lg font-medium text-gray-900 mb-2">Upload MRI Scan</h3>
                        <p className="text-sm text-gray-500">Supported formats: PNG, JPG, JPEG</p>
                    </div>

                    <div className="flex items-center justify-center w-full">
                        <label htmlFor="dropzone-file" className="flex flex-col items-center justify-center w-full h-64 border-2 border-medical-300 border-dashed rounded-lg cursor-pointer bg-medical-50 hover:bg-medical-100 transition-colors">
                            <div className="flex flex-col items-center justify-center pt-5 pb-6">
                                <Upload className="w-10 h-10 mb-3 text-medical-500" />
                                <p className="mb-2 text-sm text-gray-500"><span className="font-semibold">Click to upload</span> or drag and drop</p>
                                <p className="text-xs text-gray-500">MRI Scan (MAX. 5MB)</p>
                            </div>
                            <input id="dropzone-file" type="file" className="hidden" onChange={handleFileChange} accept="image/*" />
                        </label>
                    </div>

                    {file && (
                        <div className="mt-6 flex items-center justify-between p-4 bg-gray-50 rounded-lg">
                            <div className="flex items-center space-x-3">
                                <FileText className="text-medical-600 h-6 w-6" />
                                <span className="text-sm font-medium text-gray-900 truncate max-w-xs">{file.name}</span>
                            </div>
                            <button
                                onClick={handlePredict}
                                disabled={loading}
                                className={`px-4 py-2 rounded-md text-white font-medium transition-all ${loading ? 'bg-gray-400' : 'bg-medical-600 hover:bg-medical-700'}`}
                            >
                                {loading ? <Loader className="animate-spin h-5 w-5" /> : "Analyze Scan"}
                            </button>
                        </div>
                    )}

                    {error && (
                        <div className="mt-4 p-4 bg-red-50 text-red-700 rounded-lg flex items-center gap-2">
                            <AlertCircle className="h-5 w-5" />
                            {error}
                        </div>
                    )}
                </div>

                {/* Results Section */}
                <div className="bg-white p-8 rounded-xl shadow-lg border border-gray-100 flex flex-col items-center justify-center min-h-[400px]">
                    {!preview ? (
                        <div className="text-center text-gray-400">
                            <div className="mx-auto h-24 w-24 border-2 border-gray-200 rounded-full flex items-center justify-center mb-4">
                                <FileText className="h-10 w-10" />
                            </div>
                            <p>No image selected. Upload a scan to see the preview and results.</p>
                        </div>
                    ) : (
                        <div className="w-full">
                            <div className="relative mb-6 rounded-lg overflow-hidden shadow-md mx-auto max-w-xs">
                                <img src={preview} alt="MRI Preview" className="w-full h-auto object-cover" />
                            </div>

                            {result && (
                                <div className={`p-6 rounded-xl border-l-4 ${result.has_tumor ? 'bg-red-50 border-red-500' : 'bg-green-50 border-green-500'} animate-fade-in`}>
                                    <div className="flex items-center mb-2">
                                        {result.has_tumor ? (
                                            <XCircle className="h-6 w-6 text-red-600 mr-2" />
                                        ) : (
                                            <CheckCircle className="h-6 w-6 text-green-600 mr-2" />
                                        )}
                                        <h3 className={`text-xl font-bold ${result.has_tumor ? 'text-red-800' : 'text-green-800'}`}>
                                            {result.label.toUpperCase()}
                                        </h3>
                                    </div>
                                    <div className="mt-2">
                                        <div className="flex justify-between text-sm font-medium text-gray-600 mb-1">
                                            <span>Model Confidence</span>
                                            <span>{(result.confidence * 100).toFixed(2)}%</span>
                                        </div>
                                        <div className="w-full bg-gray-200 rounded-full h-2.5">
                                            <div
                                                className={`h-2.5 rounded-full ${result.has_tumor ? 'bg-red-600' : 'bg-green-600'}`}
                                                style={{ width: `${result.confidence * 100}%` }}
                                            ></div>
                                        </div>
                                    </div>
                                    <p className="mt-4 text-sm text-gray-500">
                                        * This is an AI-generated result and should not replace professional medical advice.
                                    </p>
                                </div>
                            )}
                        </div>
                    )}
                </div>
            </div>
        </div>
    );
};

export default Predict;

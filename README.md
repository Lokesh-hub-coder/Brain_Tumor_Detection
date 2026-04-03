Listed directory Brain_Tumor_Detection
Listed directory BrainTumorDetection
Listed directory frontend
Listed directory frontend
Listed directory backend
Viewed main.py:1-33
Viewed requirements.txt:1-11
Viewed api.py:1-81
Listed directory models
Viewed mock_main.py:1-44

To run the **Brain Tumor Detection** project, you need to start both the **Backend (FastAPI)** and the **Frontend (React/Vite)**. Since you are on Windows, I recommend using two separate Terminal/PowerShell windows.

### 1. Backend Setup (AI Engine)
The backend handles the MRI image processing using TensorFlow.

1.  Open a Terminal and navigate to the backend directory:
    ```powershell
    cd "c:\Users\SHREYASH\OneDrive\Desktop\VI SEM PROJECT\Lokesh\Brain_Tumor_Detection\BrainTumorDetection\backend"
    ```
2.  Install the required Python dependencies:
    ```powershell
    pip install -r requirements.txt
    ```
3.  Start the backend server:
    ```powershell
    python main.py
    ```
    *The API will be available at `http://localhost:8000`.*

> [!TIP]
> **Use Mock Mode:** If you don't have TensorFlow installed or just want to test the UI quickly without the real AI model, run `python mock_main.py` instead of `main.py`.

---

### 2. Frontend Setup (Dashboard)
The frontend provides the premium cinematic interface for uploading MRI scans.

1.  Open a **second** Terminal window and navigate to the frontend directory:
    ```powershell
    cd "c:\Users\SHREYASH\OneDrive\Desktop\VI SEM PROJECT\Lokesh\Brain_Tumor_Detection\BrainTumorDetection\frontend"
    ```
2.  Install the Node.js dependencies:
    ```powershell
    npm install
    ```
3.  Start the development server:
    ```powershell
    npm run dev
    ```
4.  Open your browser and go to the URL shown in the terminal (usually `http://localhost:5173`).

---

### Troubleshooting
*   **Port Conflict:** If port `8000` or `5173` is already in use, make sure to close any other running instances of the project.
*   **Model Missing:** If the backend says the model is missing, ensure the file `classification_model_v2.h5` exists in the `BrainTumorDetection/models/` folder.
*   **Python Version:** Ensure you are using **Python 3.9 - 3.11** for best compatibility with TensorFlow.
# AI Wardrobe Assistant 🧥✨

A full-stack, AI-powered men's wardrobe assistant that recommends outfits based on your local weather, displayed on a dynamic pixel-art character.

## 🌟 Features

- **AI-Generated Recommendations**: Uses Groq AI (Llama 3.1) to suggest stylistically cohesive outfits from your own wardrobe.
- **Real-time Weather Integration**: Fetches current temperature via Open-Meteo to ensure suggestions are contextually appropriate.
- **Dynamic Pixel-Art Character**: A custom-built CSS/HTML pixel character that updates its outfit instantly.
- **Responsive Room Scene**: The indoor background changes aesthetics based on the time of day and weather conditions.
- **Local Persistence**: Stores user and wardrobe data in simple JSON files—no complex database setup required for local development.

---

## 🏗️ Project Structure

- `/backend`: Flask (Python) API for weather fetching, data management, and Groq AI integration.
- `/frontend`: Next.js (React) application with a Vanilla CSS design system.

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- Node.js 18+
- A [Groq API Key](https://console.groq.com/keys)

### 1. Setup the Backend

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```
2. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Create a `.env` file in the `backend/` directory:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   PORT=5000
   ```
5. Run the server:
   ```bash
   python app.py
   ```

### 2. Setup the Frontend

1. Navigate to the frontend directory:
   ```bash
   cd ../frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Create a `.env.local` file in the `frontend/` directory:
   ```env
   NEXT_PUBLIC_API_URL=http://localhost:5000/api
   ```
4. Run the development server:
   ```bash
   npm run dev
   ```
5. Open [http://localhost:3000](http://localhost:3000) (or the port specified in your terminal) in your browser.

---

## 🎨 Modifying the App

### Changing the Pixel Character
The character is built using CSS Grid in `frontend/src/components/PixelCharacter.js`. You can modify the grid structure or add new "layers" for accessories like hats or watches.

### Customizing the AI Prompt
The logic for how the AI selects outfits is located in `backend/utils/ai_client.py`. You can adjust the system prompt to change the "personality" or "style" of the recommendations.

### Storage
Data is saved in `backend/data/wardrobe.json` and `backend/data/user_data.json`. You can manually edit these files to quickly populate your wardrobe or reset the state.

---

## 🛠️ Built With

- **Backend**: Python, Flask, Groq SDK
- **Frontend**: Next.js, React, Vanilla CSS
- **APIs**: Groq AI, Open-Meteo

## 📄 License

This project is open-source. Feel free to modify and adapt it for your own personal use!

# Training Routine Chatbot 💪

A Streamlit web application that generates personalized weekly training routines using AI models. Users can choose between Ollama (local) or OpenRouter (cloud) AI models to create customized workout plans.

[![GitHub](https://img.shields.io/badge/GitHub-Repository-blue?logo=github)](https://github.com/AudriusRubinas/kontrolinis_testas)
[![Python](https://img.shields.io/badge/Python-3.7+-blue?logo=python)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-Web_App-red?logo=streamlit)](https://streamlit.io)

## Features

- **Dual AI Model Support**: Choose between Ollama Gemma3:4b (local) or OpenRouter Qwen3 14B (cloud)
- **Personalized Routines**: Custom training plans based on age, health status, available time, and fitness goals
- **User-Friendly Interface**: Clean, intuitive web interface built with Streamlit
- **File Export**: Save generated routines as downloadable text files
- **Safety Focused**: Includes health considerations and safety recommendations

## Requirements

- Python 3.7+
- Streamlit
- Requests
- OpenRouter client (optional, for cloud API)

## Installation

### Option 1: Clone from GitHub
```bash
git clone https://github.com/AudriusRubinas/kontrolinis_testas.git
cd kontrolinis_testas
pip install -r requirements.txt
```

### Option 2: Download ZIP
1. Download the repository as ZIP from GitHub
2. Extract to your desired location
3. Install required packages:
```bash
pip install -r requirements.txt
```

## Setup

### For Ollama (Local Model)
1. Install Ollama from https://ollama.ai/
2. Pull the Gemma3:4b model:
```bash
ollama pull gemma3:4b
```
3. Start Ollama server:
```bash
ollama serve
```

### For OpenRouter (Cloud API)
1. **Get API Key**: Sign up at https://openrouter.ai and get your API key from https://openrouter.ai/keys
2. **Add Credits**: Add credits at https://openrouter.ai/settings/credits (minimum $5 recommended)
3. **Setup API Key** (choose one method):
   - **Method A**: Copy `Open_router_Api_key.txt.example` to `Open_router_Api_key.txt` and add your key
   - **Method B**: Enter your API key directly in the app's sidebar when selecting OpenRouter

## Usage

1. Start the Streamlit application:
```bash
streamlit run training_bot.py
```

2. Open your web browser and go to the displayed URL (usually http://localhost:8501)

3. Fill in your information:
   - Age
   - Health status and any issues
   - Available training time per week
   - Main fitness goal

4. Select your preferred AI model from the sidebar

5. Click "Generate Training Routine" to get your personalized plan

6. Optionally save the routine to a text file

## Model Options

### Ollama (Gemma3:4b)
- **Pros**: Runs locally, privacy-focused, no API costs
- **Cons**: Requires local installation and computational resources
- **Best for**: Users who prefer privacy and have technical setup capability

### OpenRouter (Qwen3 14B)
- **Pros**: Cloud-based, no local setup required, high-quality responses, can input custom API key
- **Cons**: Requires API key and credits, sends data to external service
- **Best for**: Users wanting easy setup and consistently high-quality responses

## File Structure

```
├── training_bot.py          # Main application file
├── requirements.txt         # Python dependencies
├── Open_router_Api_key.txt  # OpenRouter API key
├── Program_discription.txt  # Project description
└── docs/                    # Documentation folder
    ├── ollama.md           # Ollama documentation
    ├── Openrouter.md       # OpenRouter documentation
    └── streamlit.md        # Streamlit documentation
```

## Generated Output

The application generates:
1. **Detailed weekly training routine** with specific exercises, sets, reps, and rest periods
2. **Safety considerations** based on age and health status
3. **Progression guidelines** for continuous improvement
4. **Downloadable text file** with complete routine and user information

## Troubleshooting

### Ollama Issues
- Ensure Ollama is running with `ollama serve`
- Verify the gemma3:4b model is installed with `ollama list`
- Check that port 11434 is not blocked

### OpenRouter Issues
- Verify API key is correctly saved in `Open_router_Api_key.txt`
- Check internet connection
- Ensure you have sufficient credits in your OpenRouter account

### General Issues
- Make sure all required packages are installed
- Check Python version compatibility (3.7+)
- Verify Streamlit is running on the correct port

## Disclaimer

This application generates AI-powered training routines for informational purposes only. Always consult with a healthcare provider or qualified fitness professional before starting any new exercise program, especially if you have health conditions or concerns.

## License

This project is provided as-is for educational and personal use.
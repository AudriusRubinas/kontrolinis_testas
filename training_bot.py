import streamlit as st
import requests
import json
from datetime import datetime
import os

# Set page configuration
st.set_page_config(
    page_title="Training Routine Chatbot",
    page_icon="💪",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load OpenRouter API key
def load_openrouter_key():
    """Load OpenRouter API key from session state or file"""
    # First check if user provided API key in session
    if "openrouter_api_key" in st.session_state and st.session_state.openrouter_api_key:
        return st.session_state.openrouter_api_key.strip()
    
    # Fallback to file
    try:
        with open("Open_router_Api_key.txt", "r") as f:
            key = f.read().strip()
            if key:
                return key
    except FileNotFoundError:
        pass
    
    return None

# Ollama API functions
def call_ollama_api(prompt, system_prompt=""):
    """Call Ollama API with Gemma3:4b model"""
    try:
        url = "http://localhost:11434/api/generate"
        
        # Create a more focused prompt for better performance
        full_prompt = prompt
        if system_prompt:
            full_prompt = f"{system_prompt}\n\n{prompt}"
        
        data = {
            "model": "gemma3:4b",
            "prompt": full_prompt,
            "stream": False,
            "options": {
                "temperature": 0.7,
                "top_p": 0.9,
                "num_predict": 1500,  # Limit response length for faster generation
                "top_k": 40
            }
        }
        
        # Increase timeout for training routine generation
        response = requests.post(url, json=data, timeout=120)
        
        if response.status_code == 200:
            result = response.json()
            return result.get("response", "No response generated")
        else:
            return f"Error: Ollama API returned status code {response.status_code}. Try using OpenRouter instead."
            
    except requests.exceptions.ConnectionError:
        return "Error: Could not connect to Ollama. Make sure Ollama is running with 'ollama serve' command. You can also try using OpenRouter instead."
    except requests.exceptions.Timeout:
        return "Error: Request to Ollama timed out. This can happen with complex requests. Try using OpenRouter for faster responses, or try again with a simpler request."
    except Exception as e:
        return f"Error calling Ollama API: {str(e)}. You can try using OpenRouter instead."

# OpenRouter API functions
def call_openrouter_api(prompt, system_prompt=""):
    """Call OpenRouter API with Qwen3 14B model"""
    api_key = load_openrouter_key()
    if not api_key:
        return "Error: OpenRouter API key not available. Please check the Open_router_Api_key.txt file."
    
    url = "https://openrouter.ai/api/v1/chat/completions"
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://localhost:8501",
        "X-Title": "Training Routine Chatbot"
    }
    
    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": prompt})
    
    # Try Qwen models as specified in requirements
    models_to_try = [
        "qwen/qwen-2.5-14b-instruct",
        "qwen/qwen-2-72b-instruct", 
        "openai/gpt-4o-mini"  # fallback
    ]
    
    last_error = None
    
    for model in models_to_try:
        try:
            data = {
                "model": model,
                "messages": messages,
                "temperature": 0.7,
                "max_tokens": 2000,
                "top_p": 0.9
            }
            
            # Increased timeout for complex training routine generation
            response = requests.post(url, headers=headers, json=data, timeout=60)
            
            if response.status_code == 200:
                result = response.json()
                return result["choices"][0]["message"]["content"]
            elif response.status_code == 400:
                # Model not available, try next one
                last_error = f"Model {model} not available"
                continue
            elif response.status_code == 401:
                return "Error: Invalid OpenRouter API key. Please check your API key in Open_router_Api_key.txt."
            elif response.status_code == 429:
                return "Error: Rate limit exceeded. Please wait a moment and try again."
            elif response.status_code == 402:
                    return "Error: Insufficient credits in your OpenRouter account. Please add credits at https://openrouter.ai/settings/credits or switch to Ollama (free local option)."
            else:
                try:
                    error_detail = response.json()
                    error_msg = error_detail.get('error', {}).get('message', 'Unknown error')
                    last_error = f"API error ({response.status_code}): {error_msg}"
                    continue
                except:
                    last_error = f"API returned status code {response.status_code}"
                    continue
                    
        except requests.exceptions.Timeout:
            last_error = "Request timed out"
            continue
        except requests.exceptions.ConnectionError:
            return "Error: Could not connect to OpenRouter. Please check your internet connection."
        except Exception as e:
            last_error = str(e)
            continue
    
    # If we get here, all models failed
    return f"Error: All OpenRouter models failed. Last error: {last_error}"


# Generate training routine
def generate_training_routine(user_data, model_choice):
    """Generate a weekly training routine based on user data"""
    
    system_prompt = """You are a professional fitness trainer with expertise in creating personalized training routines. 
    You create safe, effective, and realistic weekly training programs based on individual needs and constraints.
    
    Your task is to create a detailed weekly training routine that includes:
    1. Specific exercises for each day
    2. Sets, reps, and rest periods
    3. Progression guidelines
    4. Safety considerations based on health issues
    5. Modifications based on available time
    6. Clear structure that can be repeated weekly
    
    Format your response as a structured weekly plan with clear day-by-day breakdown."""
    
    prompt = f"""
    Please create a personalized weekly training routine for a person with the following information:
    
    Age: {user_data['age']} years old
    Health Status/Issues: {user_data['health']}
    Available Training Time: {user_data['time']} per week
    Main Goal: {user_data['goal']}
    
    Please provide a detailed weekly training routine that:
    - Is safe and appropriate for their age and health condition
    - Fits within their available time constraints
    - Effectively works toward their stated goal
    - Can be repeated weekly for consistent progress
    - Includes specific exercises, sets, reps, and rest periods
    - Provides beginner-friendly alternatives when needed
    - Includes warm-up and cool-down recommendations
    
    Structure the routine clearly by days of the week.
    """
    
    if model_choice == "Ollama (Gemma3:4b)":
        return call_ollama_api(prompt, system_prompt)
    else:
        return call_openrouter_api(prompt, system_prompt)

# Save routine to file
def save_routine_to_file(routine_text, user_data):
    """Save the generated routine to a text file"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"training_routine_{timestamp}.txt"
    
    content = f"""PERSONALIZED TRAINING ROUTINE
Generated on: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

USER INFORMATION:
- Age: {user_data['age']} years
- Health Status: {user_data['health']}
- Available Time: {user_data['time']}
- Main Goal: {user_data['goal']}

WEEKLY TRAINING ROUTINE:
{routine_text}

---
This routine should be followed consistently each week.
Remember to listen to your body and adjust as needed.
Consult with a healthcare provider before starting any new exercise program.
"""
    
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(content)
        return filename
    except Exception as e:
        st.error(f"Error saving file: {str(e)}")
        return None

# Main Streamlit app
def main():
    st.title("💪 Personal Training Routine Chatbot")
    st.markdown("Get a personalized weekly training routine tailored to your needs!")
    
    # Sidebar for model selection
    with st.sidebar:
        st.header("🤖 Select AI Model")
        model_choice = st.radio(
            "Choose your preferred AI model:",
            ["Ollama (Gemma3:4b)", "OpenRouter (Qwen3 14B)"],
            help="Ollama runs locally, OpenRouter uses cloud API"
        )
        
        # OpenRouter API Key input (only show if OpenRouter is selected)
        if model_choice == "OpenRouter (Qwen3 14B)":
            st.markdown("---")
            st.subheader("🔑 OpenRouter API Key")
            
            # Check if we have a key from file
            file_key = None
            try:
                with open("Open_router_Api_key.txt", "r") as f:
                    file_key = f.read().strip()
            except:
                pass
            
            if file_key:
                st.info("✅ API key loaded from file")
                if st.checkbox("Use different API key", help="Check this to enter a different API key"):
                    api_key_input = st.text_input(
                        "Enter your OpenRouter API key:",
                        type="password",
                        placeholder="sk-or-v1-...",
                        help="Get your API key from https://openrouter.ai/keys"
                    )
                    if api_key_input:
                        st.session_state.openrouter_api_key = api_key_input
                        st.success("✅ Custom API key set!")
                else:
                    # Clear any custom key if checkbox is unchecked
                    if "openrouter_api_key" in st.session_state:
                        del st.session_state.openrouter_api_key
            else:
                st.warning("⚠️ No API key found in file")
                api_key_input = st.text_input(
                    "Enter your OpenRouter API key:",
                    type="password",
                    placeholder="sk-or-v1-...",
                    help="Get your API key from https://openrouter.ai/keys"
                )
                if api_key_input:
                    st.session_state.openrouter_api_key = api_key_input
                    st.success("✅ API key set!")
                
                st.markdown("""
                **How to get an API key:**
                1. Visit [OpenRouter.ai](https://openrouter.ai)
                2. Sign up/Login to your account
                3. Go to [API Keys](https://openrouter.ai/keys)
                4. Create a new API key
                5. Add credits at [Settings](https://openrouter.ai/settings/credits)
                """)
        
        # Test connection button
        if st.button("🔍 Test Connection", help="Test if the selected model is working"):
            with st.spinner("Testing connection..."):
                if model_choice == "Ollama (Gemma3:4b)":
                    test_result = call_ollama_api("Hello, respond with just 'Connection successful!'", "")
                else:
                    test_result = call_openrouter_api("Hello, respond with just 'Connection successful!'", "")
                
                if test_result.startswith("Error:"):
                    st.error(f"❌ {test_result}")
                else:
                    st.success("✅ Connection successful!")
        
        st.markdown("---")
        st.header("📊 Model Status")
        
        # Quick status check
        col1, col2 = st.columns(2)
        with col1:
            st.write("**Ollama**")
            try:
                response = requests.get("http://localhost:11434/api/tags", timeout=2)
                if response.status_code == 200:
                    st.success("🟢 Ready")
                else:
                    st.error("🔴 Error")
            except:
                st.warning("🟡 Offline")
        
        with col2:
            st.write("**OpenRouter**")
            api_key = load_openrouter_key()
            if api_key and len(api_key) > 40:
                # Quick credit check
                try:
                    test_response = requests.post(
                        "https://openrouter.ai/api/v1/chat/completions",
                        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
                        json={"model": "qwen/qwen-2.5-14b-instruct", "messages": [{"role": "user", "content": "test"}], "max_tokens": 1},
                        timeout=3
                    )
                    if test_response.status_code == 200:
                        st.success("🟢 Ready")
                    elif test_response.status_code == 402:
                        st.warning("🟡 No Credits")
                    elif test_response.status_code == 400:
                        st.warning("🟡 Model Issue")
                    else:
                        st.error("🔴 Error")
                except:
                    st.warning("🟡 Unknown")
            else:
                st.error("🔴 No Key")
        
        st.markdown("---")
        st.header("ℹ️ About")
        st.markdown("""
        This chatbot creates personalized training routines based on:
        - Your age and health condition
        - Available training time
        - Fitness goals
        
        The routine is designed to be repeated weekly for consistent progress.
        """)
    
    # Main content area
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.header("📝 Your Information")
        
        # User input form
        with st.form("user_info_form"):
            age = st.number_input(
                "Age (years)",
                min_value=13,
                max_value=100,
                value=25,
                help="Enter your age in years"
            )
            
            health = st.text_area(
                "Health Status & Issues",
                placeholder="e.g., No health issues / Back pain / Knee problems / Heart condition / etc.",
                help="Describe any health conditions, injuries, or limitations",
                height=100
            )
            
            time = st.selectbox(
                "Available Training Time per Week",
                [
                    "1-2 hours per week",
                    "3-4 hours per week", 
                    "5-6 hours per week",
                    "7-8 hours per week",
                    "More than 8 hours per week"
                ],
                help="How much time can you dedicate to training each week?"
            )
            
            goal = st.selectbox(
                "Main Fitness Goal",
                [
                    "Gain muscle mass",
                    "Lose weight",
                    "Improve general fitness",
                    "Build strength",
                    "Improve endurance",
                    "Maintain current fitness"
                ],
                help="What is your primary fitness objective?"
            )
            
            submit_button = st.form_submit_button("🚀 Generate Training Routine", type="primary")
    
    with col2:
        st.header("💪 Your Training Routine")
        
        if submit_button:
            # Validate inputs
            if not health.strip():
                st.error("Please provide information about your health status (even if you have no issues).")
                return
            
            # Prepare user data
            user_data = {
                'age': age,
                'health': health,
                'time': time,
                'goal': goal
            }
            
            # Show loading message with model-specific tips
            loading_msg = f"Generating your personalized training routine using {model_choice}..."
            if model_choice == "Ollama (Gemma3:4b)":
                loading_msg += " This may take 1-2 minutes for complex routines."
            
            with st.spinner(loading_msg):
                routine = generate_training_routine(user_data, model_choice)
            
            # Display the routine
            if routine.startswith("Error:"):
                st.error(routine)
                
                # Suggest alternative model if one fails
                if model_choice == "Ollama (Gemma3:4b)":
                    st.info("💡 **Tip**: If Ollama is having issues, try switching to OpenRouter (Qwen3 14B) in the sidebar for faster, more reliable responses.")
                else:
                    st.info("💡 **Tip**: If OpenRouter is having issues, you can try switching to Ollama (Gemma3:4b) in the sidebar (free local option), or check your API key and account credits.")
                    
                    # Special handling for credit issues
                    if "Insufficient credits" in routine:
                        st.warning("🔄 **Quick Fix**: Switch to 'Ollama (Gemma3:4b)' in the sidebar for a free local alternative!")
                    
            else:
                st.success("✅ Your personalized training routine is ready!")
                
                # Display routine in an expandable section
                with st.expander("📋 View Your Training Routine", expanded=True):
                    st.markdown(routine)
                
                # Save to file button
                if st.button("💾 Save Routine to File", type="secondary"):
                    filename = save_routine_to_file(routine, user_data)
                    if filename:
                        st.success(f"✅ Routine saved to file: {filename}")
                        
                        # Provide download button
                        with open(filename, 'r', encoding='utf-8') as f:
                            file_content = f.read()
                        
                        st.download_button(
                            label="📥 Download Training Routine",
                            data=file_content,
                            file_name=filename,
                            mime="text/plain"
                        )
        else:
            st.info("👆 Fill in your information and click 'Generate Training Routine' to get started!")
    
    # Footer
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center; color: #666;'>
        <p>💡 <strong>Disclaimer:</strong> This is an AI-generated training routine. 
        Always consult with a healthcare provider before starting any new exercise program, 
        especially if you have health conditions or concerns.</p>
        </div>
        """, 
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()
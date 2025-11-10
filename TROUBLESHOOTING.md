# TROUBLESHOOTING GUIDE 🔧

## Common Issues and Solutions

### 1. "Request to Ollama timed out" Error

**Problem**: Ollama is taking too long to respond or not responding at all.

**Solutions**:
- ✅ **Switch to OpenRouter**: Use the OpenRouter model instead for faster responses
- ✅ **Restart Ollama**: Stop and restart Ollama service
  ```bash
  # Stop Ollama (if running as service)
  pkill ollama
  
  # Start Ollama again
  ollama serve
  ```
- ✅ **Check Ollama Status**: Make sure Ollama is running
  ```bash
  ollama list  # Should show available models
  ```
- ✅ **Simplify Request**: Try with simpler health information or goals first

### 2. "Could not connect to Ollama" Error

**Problem**: Ollama service is not running or not accessible.

**Solutions**:
- ✅ **Start Ollama Service**:
  ```bash
  ollama serve
  ```
- ✅ **Check if Gemma3:4b is installed**:
  ```bash
  ollama list
  # If not listed, install it:
  ollama pull gemma3:4b
  ```
- ✅ **Use Alternative**: Switch to OpenRouter in the sidebar

### 3. OpenRouter API Errors

**Problem**: Issues with OpenRouter API calls.

**Common Error Messages and Solutions**:

#### "Invalid OpenRouter API key"
- ✅ Check that `Open_router_Api_key.txt` contains a valid API key
- ✅ Verify the key starts with `sk-or-v1-`
- ✅ Make sure there are no extra spaces or characters

#### "Insufficient credits"
- ✅ **Immediate Solution**: Switch to Ollama (Gemma3:4b) in the sidebar - it's completely free!
- ✅ Add credits to your OpenRouter account at https://openrouter.ai/settings/credits
- ✅ Check your account balance at https://openrouter.ai/
- ✅ Minimum purchase is usually $5 which provides many API calls

#### "Rate limit exceeded"
- ✅ Wait a few minutes before trying again
- ✅ Use Ollama as alternative
- ✅ Upgrade your OpenRouter plan if needed

### 4. Application Won't Start

**Problem**: Streamlit application fails to start.

**Solutions**:
- ✅ **Check Python Environment**:
  ```bash
  python test_setup.py
  ```
- ✅ **Install Missing Dependencies**:
  ```bash
  pip install -r requirements.txt
  ```
- ✅ **Use Virtual Environment**:
  ```bash
  source .venv/bin/activate  # If using virtual environment
  streamlit run training_bot.py
  ```

### 5. Slow Response Times

**Problem**: AI models are responding very slowly.

**Solutions**:
- ✅ **Use OpenRouter**: Generally faster than local Ollama
- ✅ **Simplify Input**: Use shorter, more concise health descriptions
- ✅ **Check System Resources**: Close other heavy applications
- ✅ **Try Different Times**: Server load may vary

### 6. Generated Routine Quality Issues

**Problem**: Training routine is not detailed enough or inappropriate.

**Solutions**:
- ✅ **Be More Specific**: Provide detailed health information and goals
- ✅ **Try Different Model**: Switch between Ollama and OpenRouter
- ✅ **Regenerate**: Click the button again for a different result
- ✅ **Include More Context**: Mention specific equipment, experience level, etc.

## Quick Diagnostic Commands

Run these commands to check your setup:

```bash
# Test overall setup
python test_setup.py

# Check Ollama status
curl http://localhost:11434/api/tags

# Check OpenRouter key
cat Open_router_Api_key.txt | wc -c  # Should be > 50 characters

# Check Python packages
pip list | grep -E "(streamlit|requests)"
```

## Model Status Indicators

In the sidebar, you'll see status indicators:
- 🟢 **Ready**: Model is available and working
- 🟡 **Offline**: Ollama is not running (can be started)
- 🔴 **Error**: There's an issue that needs fixing

## Getting Help

1. **Use the Test Connection button** in the sidebar to verify your selected model
2. **Check the Model Status** indicators in the sidebar
3. **Try the alternative model** if one isn't working
4. **Run the test setup script**: `python test_setup.py`
5. **Check the console output** where you started Streamlit for error details

## Performance Tips

- **OpenRouter** is generally faster and more reliable
- **Ollama** is free but requires more system resources
- **Be specific** in your health and goal descriptions for better results
- **Save successful routines** to avoid regenerating

---

If you continue having issues, try running `python test_setup.py` to diagnose the problem automatically.
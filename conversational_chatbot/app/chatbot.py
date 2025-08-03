from transformers import pipeline, set_seed

# Create chatbot pipeline
chatbot = pipeline('text-generation', model='microsoft/DialoGPT-medium')
set_seed(42)

def get_bot_response(user_input):
    prompt = f"User: {user_input}\nBot:"
    response = chatbot(prompt, max_length=100, pad_token_id=50256, num_return_sequences=1)
    full_text = response[0]['generated_text']
    
    # Extract only the bot's part from the full text
    if "Bot:" in full_text:
        return full_text.split("Bot:")[-1].strip()
    else:
        return full_text.strip()

from .security import validate_file, sanitize_input
from .prompt_templates import build_refactor_prompt
from .llm_client import LLMClient

def process_file(input_path: str, output_path: str = None, language: str = "python", explain: bool = False):
    """Orchestrates the validation, sanitization, and LLM communication."""
    
    # 1. Security Validation
    validate_file(input_path)
    
    with open(input_path, 'r', encoding='utf-8') as f:
        raw_code = f.read()
        
    # 2. Input Sanitization
    safe_code = sanitize_input(raw_code)
    
    # 3. Prompt Construction
    prompt = build_refactor_prompt(safe_code, language)
    
    # 4. LLM Call
    llm = LLMClient()
    print("🤖 Analyzing and refactoring code via Groq...")
    response = llm.generate_refactor(prompt)
    
    # 5. Handle Output
    if explain or not output_path:
        # If no output file is specified, or explain flag is true, print the whole CoT response
        print("\n" + "="*50 + "\n")
        print(response)
        print("\n" + "="*50 + "\n")
    
    if output_path:
        # Extract just the code block if an output file is requested
        code_block_start = response.find(f"```{language}")
        if code_block_start != -1:
            code_start = code_block_start + len(f"```{language}") + 1
            code_end = response.find("```", code_start)
            clean_code = response[code_start:code_end].strip()
        else:
            # Fallback if the LLM formatting varied slightly
            clean_code = response
            
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(clean_code)
        print(f"✅ Cleaned code saved to: {output_path}")
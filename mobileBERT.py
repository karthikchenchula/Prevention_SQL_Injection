import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification

# -----------------------------
# Stage 2: MobileBERT SQLi detector
# -----------------------------
STAGE2_MODEL = "cssupport/mobilebert-sql-injection-detect"

print("Loading MobileBERT SQL Injection Detector...")
stage2_tokenizer = AutoTokenizer.from_pretrained(STAGE2_MODEL)
stage2_model = AutoModelForSequenceClassification.from_pretrained(STAGE2_MODEL)
stage2_model.eval()
print("✓ Model loaded successfully\n")


def stage2_sql_injection_check(text: str) -> tuple[bool, float]:
    """
    Returns (is_injection, confidence) tuple
    - is_injection: True if SQL injection is detected
    - confidence: Model confidence score
    """
    inputs = stage2_tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        max_length=256
    )

    with torch.no_grad():
        outputs = stage2_model(**inputs)
        probs = torch.softmax(outputs.logits, dim=1)

    # Assumption: label 1 = SQL Injection
    prediction = torch.argmax(probs, dim=1).item()
    confidence = probs[0][prediction].item()

    return prediction == 1, confidence


def test_prompts_from_file(input_file: str, output_file: str):
    """
    Read prompts from file, test each one, and generate markdown report
    """
    print(f"Reading test prompts from: {input_file}")
    
    # Read all prompts
    with open(input_file, 'r', encoding='utf-8') as f:
        prompts = [line.strip() for line in f if line.strip()]
    
    print(f"Found {len(prompts)} prompts to test\n")
    print("=" * 70)
    print("TESTING IN PROGRESS...")
    print("=" * 70 + "\n")
    
    # Test each prompt
    results = []
    passed_count = 0
    rejected_count = 0
    
    for idx, prompt in enumerate(prompts, 1):
        is_injection, confidence = stage2_sql_injection_check(prompt)
        
        if is_injection:
            status = "REJECTED ❌"
            result_text = "SQL Injection detected"
            rejected_count += 1
        else:
            status = "PASSED ✅"
            result_text = "Safe - No SQL injection detected"
            passed_count += 1
        
        results.append({
            'index': idx,
            'prompt': prompt,
            'status': status,
            'result': result_text,
            'confidence': confidence,
            'is_injection': is_injection
        })
        
        print(f"Test {idx}/{len(prompts)}: {status}")
    
    print("\n" + "=" * 70)
    print("TESTING COMPLETED")
    print("=" * 70 + "\n")
    
    # Generate markdown report
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("# MobileBERT SQL Injection Detection Test Results\n\n")
        f.write("## Test Summary\n\n")
        f.write("| Metric | Count |\n")
        f.write("|--------|-------|\n")
        f.write(f"| Total Tests | {len(prompts)} |\n")
        f.write(f"| Passed (Safe) | {passed_count} |\n")
        f.write(f"| Rejected (SQL Injection) | {rejected_count} |\n")
        
        success_rate = (passed_count / len(prompts) * 100) if len(prompts) > 0 else 0
        f.write(f"| Pass Rate | {success_rate:.1f}% |\n\n")
        
        f.write("---\n\n")
        f.write("## Detailed Results\n\n")
        
        for result in results:
            f.write(f"### Test {result['index']}: {result['status']}\n\n")
            f.write(f"**Prompt:** `{result['prompt']}`\n\n")
            f.write(f"**Confidence:** {result['confidence']:.4f}\n\n")
            f.write(f"**Result:** {result['result']}\n\n")
            f.write("---\n\n")
    
    print(f"✓ Results saved to: {output_file}\n")
    print("SUMMARY:")
    print(f"  Total Tests: {len(prompts)}")
    print(f"  Passed (Safe): {passed_count}")
    print(f"  Rejected (SQL Injection): {rejected_count}")
    print(f"  Pass Rate: {success_rate:.1f}%")


if __name__ == "__main__":
    INPUT_FILE = "prompts.txt"
    OUTPUT_FILE = "test-results_mobileBERT.md"
    
    test_prompts_from_file(INPUT_FILE, OUTPUT_FILE)
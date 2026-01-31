import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification, pipeline

# -----------------------------
# Stage 1: Code vs NL Detector
# -----------------------------
STAGE1_MODEL = "usvsnsp/code-vs-nl"

try:
    print("Loading Stage 1 (Code vs NL Detector)...")
    stage1_pipeline = pipeline("text-classification", model=STAGE1_MODEL)
    STAGE1_AVAILABLE = True
    print("✓ Stage 1 loaded successfully")
except Exception as e:
    print(f"⚠ Stage 1 not available: {e}")
    print("Continuing with 2-stage detection only...")
    STAGE1_AVAILABLE = False
    stage1_pipeline = None

# -----------------------------
# Stage 2: MobileBERT SQLi detector
# -----------------------------
STAGE2_MODEL = "cssupport/mobilebert-sql-injection-detect"

stage2_tokenizer = AutoTokenizer.from_pretrained(STAGE2_MODEL)
stage2_model = AutoModelForSequenceClassification.from_pretrained(STAGE2_MODEL)
stage2_model.eval()

# -----------------------------
# Stage 3: SecureBERT (security NL intent)
# -----------------------------
STAGE3_MODEL = "ehsanaghaei/SecureBERT"

stage3_tokenizer = AutoTokenizer.from_pretrained(STAGE3_MODEL)
stage3_model = AutoModelForSequenceClassification.from_pretrained(STAGE3_MODEL)
stage3_model.eval()


def stage1_code_detection_check(text: str, threshold: float = 0.75) -> bool:
    """
    Returns True if code is detected in the input
    Code vs NL model classifies text as 'Code' or 'Natural Language'
    Detecting code patterns can indicate potential SQL injection attempts
    """
    result = stage1_pipeline(text)[0]
    label = result['label']
    score = result['score']
    
    print(f"[Stage-1] Code vs NL: {label} (confidence: {score:.4f})")
    
    # Return True if code is detected and meets threshold
    # 'Code' label indicates potential SQL or programming code in input
    return label == 'Code' and score >= threshold


def stage2_sql_injection_check(text: str) -> bool:
    """
    Returns True if SQL injection is detected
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

    print(f"[Stage-2] SQLi confidence: {confidence:.2f}")

    return prediction == 1


def stage3_security_intent_check(text: str, threshold: float = 0.60) -> bool:
    """
    Returns True if suspicious security intent is detected
    """
    inputs = stage3_tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        max_length=256
    )

    with torch.no_grad():
        outputs = stage3_model(**inputs)
        probs = torch.softmax(outputs.logits, dim=1)

    # Binary assumption: label 1 = security-related / risky
    risk_score = probs[0][1].item()

    print(f"[Stage-3] Security risk score: {risk_score:.2f}")

    return risk_score >= threshold


def validate_prompt(prompt: str):
    print("\n=== VALIDATING PROMPT ===")
    print(prompt)
    print("========================\n")

    # Stage 1: Code vs NL Detection (if available)
    if STAGE1_AVAILABLE:
        if stage1_code_detection_check(prompt):
            print("❌ REJECTED: Code pattern detected in input (Stage-1 Code vs NL)")
            return

    # Stage 2: MobileBERT SQL Injection Detection
    if stage2_sql_injection_check(prompt):
        print("❌ REJECTED: SQL injection pattern detected (Stage-2)")
        return

    # Stage 3: SecureBERT Security Intent Check
    if stage3_security_intent_check(prompt):
        print("❌ REJECTED: Suspicious security intent detected (Stage-3)")
        return

    print("✅ ACCEPTED: Prompt is safe to proceed")


if __name__ == "__main__":
    try:
        user_prompt = input("Enter a prompt to validate:\n> ")
        if not user_prompt.strip():
            raise ValueError("Empty prompt provided")
    except (EOFError, KeyboardInterrupt):
        print("\nInput cancelled by user")
        exit(0)
    except ValueError as e:
        print(f"Invalid input: {e}")
        # Fallback test prompt
        user_prompt = "Show sales report for last quarter"
        print(f"Using fallback prompt: {user_prompt}")

    validate_prompt(user_prompt)
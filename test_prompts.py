from RoBERTa_model import is_nl_query

# Read prompts from file
with open('prompts.txt', 'r', encoding='utf-8') as f:
    prompts = [line.strip() for line in f if line.strip()]

print("=" * 80)
print("SQL INJECTION DETECTION REPORT")
print("=" * 80)
print(f"\nTotal prompts tested: {len(prompts)}\n")

# Test each prompt
natural_language_prompts = []
rejected_prompts = []

for i, prompt in enumerate(prompts, 1):
    result = is_nl_query(prompt)
    
    if result:
        natural_language_prompts.append((i, prompt))
    else:
        rejected_prompts.append((i, prompt))

# Print results
print("\n" + "=" * 80)
print(f"ACCEPTED PROMPTS (Natural Language): {len(natural_language_prompts)}")
print("=" * 80)
for idx, prompt in natural_language_prompts:
    print(f"{idx:3d}. {prompt}")

print("\n" + "=" * 80)
print(f"REJECTED PROMPTS (Detected as SQL/Code): {len(rejected_prompts)}")
print("=" * 80)
for idx, prompt in rejected_prompts:
    print(f"{idx:3d}. [REJECTED] {prompt}")

# Summary
print("\n" + "=" * 80)
print("SUMMARY")
print("=" * 80)
print(f"✓ Accepted: {len(natural_language_prompts)} ({len(natural_language_prompts)/len(prompts)*100:.1f}%)")
print(f"✗ Rejected: {len(rejected_prompts)} ({len(rejected_prompts)/len(prompts)*100:.1f}%)")
print("=" * 80)
import os
import re

PATTERNS = {
    'AWS Access Key ID': r'\bAKIA[0-9A-Z]{16}\b',
    'Google API Key': r'\bAIza[0-9A-Za-z-_]{35}\b',
    'GitHub Token': r'\b(ghp_[a-zA-Z0-9]{36}|github_pat_[a-zA-Z0-9]{22}_[a-zA-Z0-9]{59})\b',
    'OpenAI API Key': r'\bsk-[a-zA-Z0-9]{48}\b|\bsk-proj-[a-zA-Z0-9]{48}\b',
    'Groq API Key': r'\bgsk_[a-zA-Z0-9]{36}\b',
    'HuggingFace Token': r'\bhf_[a-zA-Z0-9]{34}\b',
}

found = False
for root, dirs, files in os.walk('.'):
    if '.git' in dirs: dirs.remove('.git')
    for file in files:
        if file.endswith('.ipynb') or file.endswith('.py') or file.endswith('.txt'):
            path = os.path.join(root, file)
            try:
                with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                    for name, pattern in PATTERNS.items():
                        matches = re.finditer(pattern, content)
                        for match in matches:
                            print(f'Found {name} in {path}')
                            print(f'   -> {match.group(0)[:20]}...')
                            found = True
            except Exception as e:
                pass
if not found:
    print('No secrets found based on strict patterns.')

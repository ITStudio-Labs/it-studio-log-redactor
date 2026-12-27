import re
PEM=re.compile(r"-----BEGIN [^-\r\n]*PRIVATE KEY-----[\s\S]*?(?:-----END [^-\r\n]*PRIVATE KEY-----|\Z)",re.I)
AUTH=re.compile(r"(?i)(\bAuthorization\b[\s\"']*[:=]\s*[\"']?)(?:Bearer|Basic)\s+[^\s,;\"'}]+")
# Whole remainder of a credential-bearing line is removed on purpose;
# this is conservative and may remove useful nonsecret diagnostic context.
ASSIGN=re.compile(r"(?im)(\b(?:[\w-]*(?:password|passwd|secret|api[_-]?key|access[_-]?token|refresh[_-]?token|private[_-]?key|client[_-]?secret|auth[_-]?token|credential)[\w-]*|token)\b[\s\"']*[:=]\s*)[^\r\n]+")
EMAIL=re.compile(r"(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b")
IP=re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
def redact(text,personal=False):
    if len(text)>5_000_000:raise ValueError("Text limit: 5 MB.")
    text=PEM.sub("[REDACTED PRIVATE KEY]",text)
    text=AUTH.sub(lambda m:m.group(1)+"[REDACTED AUTH]",text)
    text=ASSIGN.sub(lambda m:m.group(1)+"[REDACTED VALUE]",text)
    if personal:
        text=EMAIL.sub("[REDACTED EMAIL]",text);text=IP.sub("[REDACTED IPv4-like]",text)
    return text

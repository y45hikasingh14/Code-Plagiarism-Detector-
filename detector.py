import io
import keyword
import tokenize

CHUNK_SIZE = 5

# Token types that carry no meaning for comparison
IGNORED = {
    tokenize.COMMENT, tokenize.NL, tokenize.NEWLINE,
    tokenize.INDENT, tokenize.DEDENT, tokenize.ENDMARKER,
}


def clean_tokens(source):
    """Turn Python code into a list of (token, line_number) pairs."""
    result = []
    for tok in tokenize.generate_tokens(io.StringIO(source).readline):
        kind = tokenize.tok_name[tok.type]
        line = tok.start[0]
        if tok.type in IGNORED:
            continue
        if tok.type == tokenize.NAME:
            result.append((tok.string if keyword.iskeyword(tok.string) else "ID", line))
        elif tok.type == tokenize.NUMBER:
            result.append(("NUM", line))
        elif tok.type == tokenize.STRING or kind == "FSTRING_START":
            result.append(("STR", line))
        elif kind in ("FSTRING_MIDDLE", "FSTRING_END"):
            continue
        else:
            result.append((tok.string, line))
    return result

def make_chunks(tokens, size=CHUNK_SIZE):
    """Return the set of every run of `size` tokens in a row."""
    names = [t for t, _ in tokens]
    if not names:
        return set()
    if len(names) < size:
        return {tuple(names)}
    return {tuple(names[i:i + size]) for i in range(len(names) - size + 1)}


def similarity(source_a, source_b):
    """Percentage (0-100) of chunks the two programs share."""
    chunks_a = make_chunks(clean_tokens(source_a))
    chunks_b = make_chunks(clean_tokens(source_b))
    if not chunks_a and not chunks_b:
        return 100.0
    shared = chunks_a & chunks_b
    everything = chunks_a | chunks_b
    return round(len(shared) / len(everything) * 100, 1)

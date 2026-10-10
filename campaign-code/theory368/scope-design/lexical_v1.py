"""The inherited punctuation-free public Source lexical envelope, without Source."""
import re
import shlex

DECLARATION = re.compile(r'\b(input(?:_sort)?|output(?:_sort)?|interface)(?:\s*[:=]\s*|\s+)([A-Za-z][A-Za-z0-9_-]*)\b')
STOP = frozenset('a an the and or to of in on at by for from with without which that this these those is are be as how can supply supplies construct construction missing current remaining operand actual full retain retained preserve preserving beyond pending determine compare identify identify all every use used through while before after only into has have first more explicit new old genuine literal receiver local question required also result scope tests test proved checked admitted already localmaps mappings corrected extend establishes establish map maps'.split())
BLOCKED = frozenset(('input','output','interface','input_sort','output_sort'))


def lexical_bounds(query):
    terms = {term.casefold() for term in shlex.split(query) if term}
    if not 0 < len(query) <= 4096 or not 0 < len(terms) <= 32:
        raise ValueError('Query exceeds inherited public Source lexical budget')
    if not re.fullmatch(r'[A-Za-z0-9 ]+', query) or DECLARATION.search(query):
        raise ValueError('Lexical query has punctuation or declares typed intent')
    return dict(characters=len(query), unique_casefolded_shlex_terms=len(terms),
                max_terms=32, labelled_intent_declarations=0)


def leaves(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for child in value.values():
            yield from leaves(child)
    elif isinstance(value, list):
        for child in value:
            yield from leaves(child)


def short_query(operands, identity, used):
    text = re.sub(r'([a-z0-9])([A-Z])', r'\1 \2', ' '.join(leaves(operands)))
    terms, removed = [], []
    for term in re.findall(r'[A-Za-z0-9]+', text):
        term = term.casefold()
        if term in BLOCKED or term in STOP:
            removed.append(term)
        elif term not in terms:
            terms.append(term)
    if not terms:
        raise ValueError('Missing substantive lexical operand: ' + identity)
    query, suffix = ' '.join(terms[:32]), []
    if query in used:
        suffix = list(dict.fromkeys(term.casefold() for term in re.findall(r'[A-Za-z0-9]+', identity) if term.casefold() not in BLOCKED))[:12]
        query = ' '.join(dict.fromkeys(terms[:32 - len(suffix)] + suffix))
    if query in used:
        raise ValueError('Duplicate proposal needs a separately reviewed lexical override: ' + identity)
    lexical_bounds(query)
    used.add(query)
    return query, dict(policy='Verbatim remaining-operand lexical subset; full context is separately pinned; no inferred native intent.',
        removed_stop_or_declaration_tokens=removed, omitted_substantive_terms=terms[32:],
        disambiguation_terms=suffix, explicit_reviewable_override=False)

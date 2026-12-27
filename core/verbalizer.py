"""Narrow deterministic spoken-language baselines. AI author: Codex (OpenAI)."""
import re

NAMES = {
    '=': ('equal sign', 'Gleichheitszeichen'), '+': ('plus sign', 'Pluszeichen'),
    '-': ('minus sign', 'Minuszeichen'),
    '*': ('asterisk', 'Stern'), '/': ('slash', 'Schrägstrich'),
    '(': ('open parenthesis', 'runde Klammer auf'), ')': ('close parenthesis', 'runde Klammer zu'),
    '[': ('open bracket', 'eckige Klammer auf'), ']': ('close bracket', 'eckige Klammer zu'),
    '{': ('open brace', 'geschweifte Klammer auf'), '}': ('close brace', 'geschweifte Klammer zu'),
    '|': ('vertical bar', 'senkrechter Strich'), '<': ('less-than sign', 'Kleinerzeichen'),
    '>': ('greater-than sign', 'Grösserzeichen'), ':': ('colon', 'Doppelpunkt'),
    ',': ('comma', 'Komma'), ';': ('semicolon', 'Strichpunkt'), '.': ('dot', 'Punkt'),
    '...': ('ellipsis', 'Auslassungspunkte'), '^': ('caret', 'Dach'), '_': ('underscore', 'Unterstrich'),
    r'\ker': ('kernel', 'Kern'), r'\operatorname': ('operator name', 'Operatorname'),
    r'\oplus': ('circled plus', 'eingekreistes Plus'), r'\dim': ('dimension', 'Dimension'),
    r'\forall': ('for all', 'für alle'), r'\exists': ('there exists', 'es existiert'),
    r'\in': ('element of', 'Element von'), r'\mathbb': ('blackboard bold', 'Doppelstrich'),
    r'\neg': ('not', 'nicht'), r'\frac': ('fraction', 'Bruch'),
    r'\Rightarrow': ('double right arrow', 'doppelter Rechtspfeil'),
    r'\Leftrightarrow': ('double left right arrow', 'doppelter Links-Rechts-Pfeil'),
    r'\cup': ('union', 'Vereinigung'), r'\cap': ('intersection', 'Schnitt'),
    r'\land': ('and', 'und'), r'\lor': ('or', 'oder'),
    '∈': ('element of', 'Element von'), '∩': ('intersection', 'Schnitt'), '∪': ('union', 'Vereinigung'),
    '∧': ('and', 'und'), '∨': ('or', 'oder'), '⊆': ('subset or equal', 'Teilmenge oder gleich'),
    '⊢': ('turnstile', 'Ableitungszeichen'), '→': ('right arrow', 'Rechtspfeil'),
    '⇒': ('double right arrow', 'doppelter Rechtspfeil'), '⇔': ('double left right arrow', 'doppelter Links-Rechts-Pfeil'),
    '⊕': ('circled plus', 'eingekreistes Plus'), '¬': ('not', 'nicht'),
}
TOKEN = re.compile(r'\\[A-Za-z]+|\\[^A-Za-z]|\.\.\.|[\w]+|[^\s]')
SPACING = {r'\,', r'\;', r'\!', r'\ ', r'\quad', r'\qquad', r'\left', r'\right'}


def literal(source, language):
    """Read token names and explicitly distinguish isolated upper/lowercase letters."""
    index = 0 if language == 'en' else 1
    words = []
    for token in TOKEN.findall(source):
        if token in SPACING:
            continue
        if token in NAMES:
            words.append(NAMES[token][index])
        elif token.startswith('\\'):
            words.extend(['backslash' if index == 0 else 'Rückstrich', token[1:]])
        elif re.fullmatch(r'[A-Za-z]', token):
            case_name = ('capital', 'grosses') if token.isupper() else ('lowercase', 'kleines')
            words.append(f'{case_name[index]} {token}')
        else:
            words.append(token)
    return ' '.join(words)


def scoped_context(item, language, scope):
    context = item['context']
    if scope == 'none':
        return ''
    if scope == 'neighbor':
        return context['neighboring'][language]
    if scope == 'prior':
        return '\n'.join([context['prior'][language], context['neighboring'][language]])
    raise ValueError(f'Unknown context scope: {scope}')


BAR_CUES = {
    'cardinality': r'\b(?:cardinality|finite set|number of elements|Kardinalität|Mächtigkeit|Anzahl (?:der )?Elemente|endliche Menge)\b',
    'determinant': r'\b(?:determinant|Determinante|square matrix|quadratische Matrix)\b',
    'absolute': r'\b(?:absolute value|real number|real scalar|Absolutbetrag|Betrag|reelle Zahl|reeller Skalar)\b',
}


def contextual(item, language, scope, structural=None):
    """Recognize limited syntax patterns and preceding cues; no reference/claim access."""
    source = item['input']['text']
    context = scoped_context(item, language, scope)
    compact = re.sub(r'\s+', '', source).replace(r'\left', '').replace(r'\right', '')
    en = language == 'en'
    match = re.fullmatch(r'\|([A-Za-z])\|=(\d+)', compact)
    if match:
        symbol, value = match.groups()
        senses = [sense for sense, cue in BAR_CUES.items() if re.search(cue, context, re.I)]
        if len(senses) == 1:
            sense = senses[0]
            readings = {
                'cardinality': (f'The cardinality of {symbol} is {value}.', f'Die Mächtigkeit von {symbol} ist {value}.'),
                'determinant': (f'The determinant of {symbol} is {value}.', f'Die Determinante von {symbol} ist {value}.'),
                'absolute': (f'The absolute value of {symbol} is {value}.', f'Der Betrag von {symbol} ist {value}.'),
            }
            return readings[sense][0 if en else 1], f'bar-{sense}'
        fallback = (f'{symbol} between vertical bars equals {value}. The meaning of the bars is ambiguous.' if en
                    else f'{symbol} zwischen senkrechten Strichen ist gleich {value}. Die Bedeutung der Striche ist mehrdeutig.')
        return fallback, 'bar-ambiguous'
    match = re.fullmatch(r'([A-Za-z])=\\ker\(([A-Za-z])\)\\oplus\\operatorname\{im\}\(\2\)', compact)
    if match:
        space, operator = match.groups()
        role = re.search(r'\b(?:projection|idempotent|Projektion)\b', context, re.I)
        if role:
            return (f'{space} is the direct sum of the kernel and image of the projection {operator}.' if en else
                    f'{space} ist die direkte Summe aus Kern und Bild der Projektion {operator}.'), 'projection-direct-sum'
        return (f'{space} is the direct sum of the kernel and image of {operator}.' if en else
                f'{space} ist die direkte Summe aus Kern und Bild von {operator}.'), 'direct-sum'
    match = re.fullmatch(r'\\dim([A-Za-z])=\\dim\\ker\(([A-Za-z])\)\+\\dim\\operatorname\{im\}\(\2\)', compact)
    if match:
        space, operator = match.groups()
        return (f'The dimension of {space} equals the sum of the dimensions of the kernel and image of {operator}.' if en else
                f'Die Dimension von {space} ist die Summe der Dimensionen von Kern und Bild von {operator}.'), 'rank-nullity-identity'
    match = re.fullmatch(r'([A-Za-z])\+([A-Za-z])=([A-Za-z])', compact)
    if match and re.search(r'\b(?:subspaces?|vector spaces?|Unterr[aä]um(?:e|en)?|Unterraum|Vektorr[aä]um(?:e|en)?|Vektorraum)\b', context, re.I):
        left, right, whole = match.groups()
        return (f'The sum of subspaces {left} and {right} equals {whole}.' if en else
                f'Die Summe der Unterräume {left} und {right} ist gleich {whole}.'), 'ordinary-subspace-sum'
    match = re.fullmatch(r'const([\w]+)=\[\.\.\.newSet\(([\w]+)\)\];?', compact)
    if match and item['input']['format'] == 'code':
        output, values = match.groups()
        return (f'Create {output} as an array of the distinct values in {values}, in first occurrence order.' if en else
                f'Erzeuge {output} als Array der unterschiedlichen Werte aus {values} in der Reihenfolge ihres ersten Auftretens.'), 'js-set-spread'
    if structural:
        return structural, 'structural-fallback'
    return literal(source, language), 'literal-fallback'

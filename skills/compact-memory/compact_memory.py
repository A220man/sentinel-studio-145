import re


def compact_memory(input_text):
    """Convert prose notes to compact symbolic notation.

    Each fact is represented as <TYPE>:<VALUE>
    - note:<content> – a plain note
    - rule:<subject> => <object> – a rule or implication
    - obs:<observation> – an observation
    - task:<description> – a task

    Only one fact per line. No trailing spaces.
    Values may contain any characters except newline.
    """
    if not input_text or not input_text.strip():
        return ''

    raw_lines = input_text.strip().split('\n')
    results = []

    for line in raw_lines:
        line = line.strip()
        if not line:
            continue

        # Split on ". " (period followed by space) as sentence boundary
        if '. ' in line:
            parts = line.split('. ', 1)
            sentence1 = parts[0]  # without the trailing period
            sentence2 = parts[1]  # after period space
        else:
            sentence1 = line
            sentence2 = ''

        # Process sentence1 (strip trailing period for classification, keep cleaned text)
        s1 = sentence1.rstrip('.').strip()
        if s1:
            lower = s1.lower()
            # Check if line already has a TYPE: prefix pattern (user-applied),
            # case-insensitive match
            type_prefix_match = re.match(r'^(note|task|rule|obs):', lower)
            if type_prefix_match:
                # Strip the user's type prefix (case-insensitive) and re-classify
                content = re.sub(r'^(note|task|rule|obs):', '', s1, count=1, flags=re.IGNORECASE).strip()
                # Re-apply classification on the stripped content using its own lower
                classified = _classify_note_task(content, content.lower())
                results.append(classified)
            elif '=>' in lower:
                parts = lower.split('=>', 1)
                subject = parts[0].strip()
                obj = parts[1].strip()
                if 'should' in lower or 'must' in lower or 'need to' in lower:
                    type_tag = 'task'
                elif 'if' in lower or 'when' in lower:
                    type_tag = 'rule'
                else:
                    type_tag = 'rule'
                results.append(f'{type_tag}:{subject} => {obj}')
            elif any(kw in lower for kw in ['finish', 'implement', 'create', 'build',
                                               'write', 'code', 'develop', 'need to']):
                results.append(f'task:{s1}')
            elif _is_note_content(lower):
                results.append(f'note:{s1}')
            else:
                if 'need' in lower or 'want' in lower:
                    results.append(f'task:{s1}')
                else:
                    results.append(f'note:{s1}')

        # Process sentence2 (preserve trailing period if present)
        if sentence2:
            has_trailing_period = sentence2.endswith('.')
            s2_clean = sentence2.rstrip('.').strip()
            lower = s2_clean.lower()

            # Check if line already has a TYPE: prefix pattern, case-insensitive
            type_prefix_match = re.match(r'^(note|task|rule|obs):', lower)
            if type_prefix_match:
                # Strip the user's type prefix (case-insensitive) and re-classify
                content = re.sub(r'^(note|task|rule|obs):', '', sentence2, count=1, flags=re.IGNORECASE).strip()
                # Re-apply classification on the stripped content using its own lower
                classified = _classify_note_task(content, content.lower())
                results.append(classified if has_trailing_period else s2_clean)
            elif '=>' in lower:
                parts = lower.split('=>', 1)
                subject = parts[0].strip()
                obj = parts[1].strip()
                if 'should' in lower or 'must' in lower or 'need to' in lower:
                    type_tag = 'task'
                elif 'if' in lower or 'when' in lower:
                    type_tag = 'rule'
                else:
                    type_tag = 'rule'
                results.append(f'{type_tag}:{subject} => {obj}')
            elif any(kw in lower for kw in ['finish', 'implement', 'create', 'build',
                                               'write', 'code', 'develop', 'need to']):
                results.append(f'task:{sentence2}' if has_trailing_period else f'task:{s2_clean}')
            elif _is_note_content(lower):
                results.append(f'note:{sentence2}' if has_trailing_period else f'note:{s2_clean}')
            else:
                if 'need' in lower or 'want' in lower:
                    results.append(f'task:{sentence2}' if has_trailing_period else f'task:{s2_clean}')
                else:
                    results.append(f'note:{sentence2}' if has_trailing_period else f'note:{s2_clean}')

    return '\n'.join(results)


def _classify_note_task(content, content_lower):
    """Classify content as note or task after stripping a user's type prefix.

    If content contains '=>', it is classified as a rule with the format
    'rule:<subject> => <object>', with type_tag determined by presence of
    'should'/'must'/'need to' (task) or 'if'/'when' (rule).
    """
    if '=>' in content_lower:
        parts = content_lower.split('=>', 1)
        subject = parts[0].strip()
        obj = parts[1].strip()
        if 'should' in content_lower or 'must' in content_lower or 'need to' in content_lower:
            type_tag = 'task'
        elif 'if' in content_lower or 'when' in content_lower:
            type_tag = 'rule'
        else:
            type_tag = 'rule'
        return f'{type_tag}:{subject} => {obj}'

    if any(kw in content_lower for kw in ['finish', 'implement', 'create', 'build',
                                             'write', 'code', 'develop', 'need to']):
        return f'task:{content}'
    if _is_note_content(content_lower):
        return f'note:{content}'
    # Default: note if contains 'note' or 'remember' keyword, else task
    if re.search(r'\bnote\b', content_lower) or re.search(r'\bremember\b', content_lower):
        return f'note:{content}'
    if 'need' in content_lower or 'want' in content_lower:
        return f'task:{content}'
    return f'note:{content}'


def _is_note_content(lower):
    """Check if the lowercased text represents note-worthy content.

    Returns True if should be classified as 'note' type, False otherwise.
    Avoids matching 'note' when it appears as a type prefix already handled above.
    """
    # Check for 'note' or 'remember' as keywords indicating note content
    if re.search(r'\bnote\b', lower):
        return True
    if re.search(r'\bremember\b', lower):
        return True
    # Check for note-indicating phrases
    note_phrases = ['crucial', 'requirement']
    if any(phrase in lower for phrase in note_phrases):
        return True
    return False

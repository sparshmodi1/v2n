def generate_notes(summaries: list):
    if not summaries:
        return []

    notes = []

    for s in summaries:
        if "•" in s:
            bullets = [b.strip() for b in s.split("•") if b.strip()]
        else:
            bullets = [sentence.strip() for sentence in s.split(". ") if sentence.strip()]

        for note in bullets:
            if "here are" in note.lower() and "bullet points" in note.lower():
                continue
            notes.append(note)

    # Remove duplicates while keeping order
    seen = set()
    unique_notes = []
    for n in notes:
        if n not in seen:
            unique_notes.append(n)
            seen.add(n)

    return unique_notes  
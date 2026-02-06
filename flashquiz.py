#!/usr/bin/env python3
"""
FlashQuiz - Obsidian Quiz & Flashcard Formatter

Converts marker-based quiz templates to Obsidian callout format.

Usage:
    python flashquiz.py input.txt > output.md
    ./flashquiz.py input.md > output.md

Copyright (c) 2025 nazdridoy
Licensed under the MIT License. See LICENSE file for details.
GitHub: https://github.com/nazdridoy/obsidian-flashquiz
"""

import sys
import re
import random
from typing import List, Tuple, Optional

# Markers
MARKERS = {
    '@mc': 'mc',
    '@sata': 'sata', 
    '@tf': 'tf',
    '@fib': 'fib',
    '@match': 'match',
    '@sa': 'sa',
    '@la': 'la'
}

def bold_question_number(text: str) -> str:
    """Bold question numbers that end with ) but don't start with ("""
    match = re.match(r'^([^(\s]+\))\s+(.+)$', text)
    if match:
        return f"**{match.group(1)}** {match.group(2)}"
    return text

def parse_answer(answer_line: str) -> List[str]:
    """Parse answer line, return list of answers"""
    answer = answer_line.strip()
    if answer.startswith('= '):
        answer = answer[2:]
    elif answer.startswith('='):
        answer = answer[1:].strip()
    return [a.strip() for a in answer.split(', ')]

def get_option_text(options: dict, letter: str) -> str:
    """Get option text for a given letter"""
    return options.get(letter, letter)

def format_mc(question: str, options: dict, answers: List[str]) -> str:
    """Format Multiple Choice question"""
    question = bold_question_number(question)
    
    lines = [f"> [!question] {question}"]
    for letter, text in options.items():
        lines.append(f"> {letter}) {text}")
    
    lines.append(">> [!success]- Answer")
    answer_letter = answers[0].strip().rstrip(')')
    answer_text = get_option_text(options, answer_letter)
    lines.append(f">> {answer_letter}) {answer_text}")
    
    return '\n'.join(lines)

def format_sata(question: str, options: dict, answers: List[str]) -> str:
    """Format Select All That Apply question"""
    question = bold_question_number(question)
    
    lines = [f"> [!question] {question}"]
    for letter, text in options.items():
        lines.append(f"> {letter}) {text}")
    
    lines.append(">> [!success]- Answer")
    for answer in answers:
        answer_letter = answer.strip().rstrip(')')
        answer_text = get_option_text(options, answer_letter)
        lines.append(f">> {answer_letter}) {answer_text}")
    
    return '\n'.join(lines)

def format_tf(question: str, answers: List[str]) -> str:
    """Format True/False question"""
    question = bold_question_number(question)
    
    answer = answers[0].strip().capitalize()
    if answer.lower() in ['true', 'সত্য', 't']:
        answer = 'True'
    elif answer.lower() in ['false', 'মিথ্যা', 'f']:
        answer = 'False'
    
    lines = [
        f"> [!question] {question}",
        ">> [!success]- Answer",
        f">> {answer}"
    ]
    
    return '\n'.join(lines)

def format_fib(question: str, answers: List[str]) -> str:
    """Format Fill in the Blank question"""
    question = bold_question_number(question)
    
    lines = [
        f"> [!question] {question}",
        ">> [!success]- Answer",
        f">> {', '.join(answers)}"
    ]
    
    return '\n'.join(lines)

def format_match(question: str, pairs: List[Tuple[str, str]]) -> str:
    """Format Matching question with shuffled Group B"""
    question = bold_question_number(question)
    
    group_a_letters = 'abcdefghijklm'
    group_b_letters = 'nopqrstuvwxyz'
    
    left_items = [p[0] for p in pairs]
    right_items = [p[1] for p in pairs]
    
    shuffled_indices = list(range(len(right_items)))
    random.shuffle(shuffled_indices)
    shuffled_right = [right_items[i] for i in shuffled_indices]
    
    original_to_shuffled = {}
    for new_pos, orig_idx in enumerate(shuffled_indices):
        original_to_shuffled[orig_idx] = new_pos
    
    lines = [f"> [!question] {question}"]
    
    lines.append(">> [!example] Group A")
    for i, item in enumerate(left_items):
        lines.append(f">> {group_a_letters[i]}) {item}")
    
    lines.append(">")
    
    lines.append(">> [!example] Group B")
    for i, item in enumerate(shuffled_right):
        lines.append(f">> {group_b_letters[i]}) {item}")
    
    lines.append(">")
    
    lines.append(">> [!success]- Answer")
    for i in range(len(pairs)):
        target_pos = original_to_shuffled[i]
        lines.append(f">> {group_a_letters[i]}) -> {group_b_letters[target_pos]})")
    
    return '\n'.join(lines)

def format_sa(question: str, answers: List[str]) -> str:
    """Format Short Answer question"""
    question = bold_question_number(question)
    
    lines = [
        f"> [!question] {question}",
        ">> [!success]- Answer",
        f">> {' '.join(answers)}"
    ]
    
    return '\n'.join(lines)

def format_la(question: str, answers: List[str]) -> str:
    """Format Long Answer question"""
    return format_sa(question, answers)

def parse_question_block(lines: List[str]) -> Optional[str]:
    """Parse a question block and return formatted output"""
    if not lines:
        return None
    
    first_line = lines[0].strip()
    
    marker_type = None
    question_text = None
    
    for marker, qtype in MARKERS.items():
        if first_line.startswith(marker + ' '):
            marker_type = qtype
            question_text = first_line[len(marker) + 1:].strip()
            break
    
    if not marker_type:
        return None
    
    options = {}
    answers = []
    match_pairs = []
    
    for line in lines[1:]:
        line = line.strip()
        if not line:
            continue
        
        if line.startswith('= ') or line.startswith('='):
            answers = parse_answer(line)
        elif re.match(r'^[a-z]\)', line):
            letter = line[0]
            text = line[2:].strip()
            options[letter] = text
        elif '|' in line and marker_type == 'match':
            parts = line.split('|', 1)
            if len(parts) == 2:
                match_pairs.append((parts[0].strip(), parts[1].strip()))
    
    if marker_type == 'mc':
        return format_mc(question_text, options, answers)
    elif marker_type == 'sata':
        return format_sata(question_text, options, answers)
    elif marker_type == 'tf':
        return format_tf(question_text, answers)
    elif marker_type == 'fib':
        return format_fib(question_text, answers)
    elif marker_type == 'match':
        return format_match(question_text, match_pairs)
    elif marker_type == 'sa':
        return format_sa(question_text, answers)
    elif marker_type == 'la':
        return format_la(question_text, answers)
    
    return None

def convert_file(content: str) -> str:
    """Convert entire file content"""
    lines = content.split('\n')
    
    blocks = []
    current_block = []
    
    # Helper to check if a block is explicitly a question block
    def is_question_block(blk):
        if not blk:
            return False
        first_line = blk[0].strip()
        return any(first_line.startswith(m + ' ') for m in MARKERS.keys())

    for line in lines:
        stripped = line.strip()
        is_new_question = any(stripped.startswith(m + ' ') for m in MARKERS.keys())
        
        if is_new_question:
            # If we were building a block, save it
            if current_block:
                blocks.append(current_block)
            current_block = [line]
        elif stripped == '' and is_question_block(current_block):
            # If we encounter a blank line while inside a question block,
            # we terminate the question block.
            blocks.append(current_block)
            current_block = [line]
        else:
            # Otherwise, just append to current block (text or continuation)
            current_block.append(line)
    
    # Append the final block
    if current_block:
        blocks.append(current_block)
    
    output_parts = []
    for block in blocks:
        # Try to parse as question
        result = parse_question_block(block)
        
        if result:
            output_parts.append(result)
        else:
            # Pass through exactly as is, but skip if it's just whitespace
            # to avoid excessive newlines when joining with \n\n
            text_block = '\n'.join(block)
            if text_block.strip():
                output_parts.append(text_block)
    
    return '\n\n'.join(output_parts)

def main():
    if len(sys.argv) < 2:
        print("Usage: python flashquiz.py <input_file>", file=sys.stderr)
        print("       Output is written to stdout", file=sys.stderr)
        sys.exit(1)
    
    input_file = sys.argv[1]
    
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        print(f"Error: File '{input_file}' not found", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error reading file: {e}", file=sys.stderr)
        sys.exit(1)
    
    output = convert_file(content)
    print(output)

if __name__ == '__main__':
    main()
